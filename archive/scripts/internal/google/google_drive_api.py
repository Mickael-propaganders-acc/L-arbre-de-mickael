# ARCHIVED 2026-03-13: Google Drive API tools. Superseded by 'gog' skill (gogcli) which provides full Google Workspace CLI access (Drive, Gmail, Calendar, Docs, Sheets).

"""
Google Drive API integration for reading Google Docs content
"""

import os
from pathlib import Path
from typing import Optional, Dict, List

from dotenv import load_dotenv
from google.auth.transport.requests import Request
from google.oauth2.credentials import Credentials
from google_auth_oauthlib.flow import InstalledAppFlow
from googleapiclient.discovery import build
from googleapiclient.errors import HttpError

# ehoy root (4 levels up from google/)
EHOY_ROOT = Path(__file__).parent.parent.parent.parent

# Load environment from ehoy's secrets/.env
load_dotenv(EHOY_ROOT / "secrets" / ".env")

# OAuth scopes - readonly access to Drive
SCOPES = ["https://www.googleapis.com/auth/drive.readonly"]

# Paths for credentials (from environment or default to secrets/)
def _get_credentials_path() -> Path:
    env_path = os.getenv("GOOGLE_CREDENTIALS_FILE")
    if env_path:
        p = Path(env_path)
        return p if p.is_absolute() else EHOY_ROOT / p
    return EHOY_ROOT / "secrets" / "credentials.json"

def _get_token_path() -> Path:
    env_path = os.getenv("GOOGLE_TOKEN_FILE")
    if env_path:
        p = Path(env_path)
        return p if p.is_absolute() else EHOY_ROOT / p
    return EHOY_ROOT / "secrets" / "token.json"

CREDENTIALS_FILE = _get_credentials_path()
TOKEN_FILE = _get_token_path()


def get_drive_service():
    """Authenticate and return Google Drive API service"""
    creds = None

    # Load existing token if available
    if TOKEN_FILE.exists():
        creds = Credentials.from_authorized_user_file(str(TOKEN_FILE), SCOPES)

    # Refresh or get new credentials if needed
    if not creds or not creds.valid:
        if creds and creds.expired and creds.refresh_token:
            creds.refresh(Request())
        else:
            if not CREDENTIALS_FILE.exists():
                raise FileNotFoundError(
                    f"credentials.json not found at {CREDENTIALS_FILE}. "
                    "Download OAuth credentials from Google Cloud Console."
                )
            flow = InstalledAppFlow.from_client_secrets_file(
                str(CREDENTIALS_FILE), SCOPES
            )
            creds = flow.run_local_server(port=0)

        # Save token for future use
        with open(TOKEN_FILE, "w") as token:
            token.write(creds.to_json())

    return build("drive", "v3", credentials=creds)


def find_file_by_name(service, filename: str) -> Optional[Dict]:
    """Find a Google Doc by filename (without .gdoc extension)"""
    # Remove .gdoc extension if present
    if filename.endswith(".gdoc"):
        filename = filename[:-5]

    try:
        # Search for the file by name, including useful metadata
        # Fields: id, name, dates, starred, description, last editor, webViewLink
        # Filter: owned by me only
        query = f"name = '{filename}' and mimeType = 'application/vnd.google-apps.document' and 'me' in owners"
        results = service.files().list(
            q=query,
            spaces="drive",
            fields="files(id, name, mimeType, createdTime, modifiedTime, starred, description, lastModifyingUser/displayName, webViewLink)",
            pageSize=1
        ).execute()

        files = results.get("files", [])
        if files:
            return files[0]
        return None

    except HttpError as e:
        print(f"Error finding file: {e}")
        return None


def export_doc_content(service, file_id: str, max_length: int = 3000) -> str:
    """Export Google Doc content as plain text"""
    try:
        # Export as plain text
        content = service.files().export(
            fileId=file_id,
            mimeType="text/plain"
        ).execute()

        # Decode bytes to string
        if isinstance(content, bytes):
            content = content.decode("utf-8", errors="ignore")

        # Truncate to max length
        return content[:max_length] if len(content) > max_length else content

    except HttpError as e:
        return f"[Error exporting document: {e}]"


def get_doc_content_by_filename(filename: str, max_length: int = 3000) -> Optional[Dict]:
    """Get Google Doc content and metadata by filename - main entry point

    Returns dict with: content, createdTime, modifiedTime, starred, description, lastModifyingUser, webViewLink
    """
    try:
        service = get_drive_service()
        file_info = find_file_by_name(service, filename)

        if not file_info:
            return None

        content = export_doc_content(service, file_info["id"], max_length)

        # Extract last modifying user name if present
        last_editor = ""
        if "lastModifyingUser" in file_info:
            last_editor = file_info["lastModifyingUser"].get("displayName", "")

        return {
            "content": content,
            "createdTime": file_info.get("createdTime", ""),
            "modifiedTime": file_info.get("modifiedTime", ""),
            "starred": file_info.get("starred", False),
            "description": file_info.get("description", ""),
            "lastModifyingUser": last_editor,
            "webViewLink": file_info.get("webViewLink", "")
        }

    except Exception as e:
        return {"content": f"[Error: {e}]", "createdTime": "", "modifiedTime": "", "starred": False, "description": "", "lastModifyingUser": "", "webViewLink": ""}


def list_root_docs(limit: int = 10) -> List[Dict]:
    """List Google Docs in the root of My Drive (not in any folder), owned by me"""
    try:
        service = get_drive_service()

        # Query for docs in root folder only, owned by me
        query = (
            "mimeType = 'application/vnd.google-apps.document' "
            "and 'root' in parents "
            "and 'me' in owners "
            "and trashed = false"
        )

        results = service.files().list(
            q=query,
            spaces="drive",
            fields="files(id, name, mimeType, createdTime, modifiedTime)",
            pageSize=limit,
            orderBy="modifiedTime desc"
        ).execute()

        return results.get("files", [])

    except HttpError as e:
        print(f"Error listing files: {e}")
        return []


if __name__ == "__main__":
    # Test the module
    print("Testing Google Drive API connection...")

    try:
        docs = list_root_docs(limit=5)
        print(f"\nFound {len(docs)} Google Docs in root:")
        for doc in docs:
            print(f"  - {doc['name']}")

        if docs:
            print(f"\nFetching content of first doc: {docs[0]['name']}")
            content = get_doc_content_by_filename(docs[0]['name'])
            if content:
                print(f"Content preview ({len(content)} chars):")
                print(content[:500] + "..." if len(content) > 500 else content)

    except Exception as e:
        print(f"Error: {e}")
        print("\nMake sure you have credentials.json in the project directory.")
