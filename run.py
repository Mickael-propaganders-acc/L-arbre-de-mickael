#!/usr/bin/env python
"""
Entry point for running tools from the command line.

Usage:
    python run.py classify --content --limit 5
    python run.py read "document.gdoc"
    python run.py map --update
    python run.py search "climate"
    python run.py summary --stats
"""

import sys
import argparse


def main():
    parser = argparse.ArgumentParser(
        description="ehoy - Personal data navigation toolkit",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Commands:
  classify    Run the document classifier
  read        Read a Google Doc
  map         Update or view Drive file map
  search      Search files or documents
  summary     Query document summaries
  log         View classification log

Examples:
  python run.py classify --content --limit 5
  python run.py read "My Document.gdoc"
  python run.py map --update-all
  python run.py search --files climate
  python run.py summary --search ai
        """
    )
    parser.add_argument("command", nargs="?", choices=[
        "classify", "read", "map", "search", "summary", "log"
    ], help="Command to run")
    parser.add_argument("args", nargs="*", help="Arguments for command")

    # Parse just the command
    args, remaining = parser.parse_known_args()

    if not args.command:
        parser.print_help()
        return

    # Route to appropriate module
    if args.command == "classify":
        from toolkit.classify_drive_files import main as classify_main
        sys.argv = ["classify_drive_files.py"] + remaining
        classify_main()

    elif args.command == "read":
        from toolkit import drive_reader
        sys.argv = ["drive_reader.py"] + remaining
        # Re-run the module's CLI
        exec(open("toolkit/drive_reader.py").read().split('if __name__')[1].split('__main__":')[1])

    elif args.command == "map":
        from toolkit import folder_tree
        sys.argv = ["folder_tree.py"] + remaining
        import runpy
        runpy.run_path("toolkit/folder_tree.py", run_name="__main__")

    elif args.command == "search":
        # Quick search interface
        if "--files" in remaining:
            remaining.remove("--files")
            from toolkit.folder_tree import search_files
            pattern = remaining[0] if remaining else ""
            results = search_files(pattern)
            for r in results:
                print(r)
        elif "--docs" in remaining:
            remaining.remove("--docs")
            from toolkit.document_summaries import search_by_topic
            query = remaining[0] if remaining else ""
            results = search_by_topic(query)
            for r in results:
                print(f"{r['filename']}: {r['summary'][:80]}...")
        else:
            print("Usage: python run.py search [--files|--docs] <query>")

    elif args.command == "summary":
        import runpy
        sys.argv = ["document_summaries.py"] + remaining
        runpy.run_path("toolkit/document_summaries.py", run_name="__main__")

    elif args.command == "log":
        import runpy
        sys.argv = ["classification_log.py"] + remaining
        runpy.run_path("toolkit/classification_log.py", run_name="__main__")


if __name__ == "__main__":
    main()
