# LiveWeb Proposal {#liveweb-proposal}

## Executive Summary {#executive-summary}

HUD is bidding for a 20 task pilot and 300 task follow-on contract for the LiveWeb RFP. Our proposed eval will cover multiple domains inside the categories of digital commerce, government sites and structured information extraction from complex documents. We propose a taxonomy for the tasks as well as an environment lifecycle policy to ensure the tasks stay true to measuring the “live web”. We implement this by using archived copies of sites when applicable and having a healthcheck system for live webpages when inapplicable. 

Table of Contents

[LiveWeb Proposal](#liveweb-proposal)

[Executive Summary](#executive-summary)

[Scope](#scope)

[Methodology and Sample Tasks](#methodology-and-sample-tasks)

[Environment Reliability & Lifecycle](#environment-reliability-&-lifecycle)

[Quality Assurance](#quality-assurance)

[Deliverables and Pricing](#deliverables-and-pricing)

## Scope {#scope}

For the LiveWeb RFP, HUD will create 300 computer use retrieval tasks that are difficult to perform with just a text-based search tool. Before starting the full set of tasks, HUD will submit a 20-task pilot. Within the scope of this contract, HUD will focus on tasks that relate to digital commerce, government sites and complex formatting. 

For e-commerce, we focus on sites like Amazon or eBay, official vendor websites like [bose.com](http://bose.com) or [zara.com](http://zara.com), online storefronts for SMBs served through standalone websites and/or Shopify.

* Chatbot search is increasingly being used to find products over traditional search. A [survey from early 2025](https://www.bloomreach.com/en/news/2025/bloomreach-announces-findings-from-conversational-ai-shopping-study/) found that 61% of consumers have used consumer chatbots to help them shop.  
* e-commerce websites offer a variety of challenging UI environments for Claude to navigate.  
* e-commerce pages are typically not indexed by search engines, making this a domain where computer use and browser use agents are valuable.  
* Because digital commerce uses many images, it is by nature harder for a text-based search tool to traverse.

For government sites, HUD will focus on tasks that involve cross-referencing information across multiple documents, retrieving non-indexed information from government portals, and reviewing complicated documents and filings such as those on [sec.gov](http://sec.gov).

* Example: “Who is associated with lien ID 2341234 in the state of Illinois? How much is owed and what county is it associated with?”  
* Example: “What was Target’s after-tax ROIC (in percent) for the twelve months up to and including November 1, 2025, as reported in its tax filing?”

For complex formatting, HUD specifically seeks to create tasks that require Claude to trawl across complex UIs and documents to pull out structured information and paste it in a document that retains the original structure.

* Format the menu of [https://onigilly.com/](https://onigilly.com/) in json as a list of dictionaries with the two fields “item name” and “price”

## Methodology and Sample Tasks {#methodology-and-sample-tasks}

**Task Design**  
HUD’s tasks will consist of the following elements:

* A **prompt** that requests some information from Claude.  
* A **starting page** that will be loaded into Claude’s browser.  
* A **verifier** that judges Claude’s final response to determine whether the prompt was answered successfully.  
  * **Rule-based verifiers** will use regex to grade Claude’s response or perform a deterministic check on the environment state (e.g., seeing how a spreadsheet has been edited).  
  * **Rubric verifiers** will provide a rubric to a LLM-as-judge to grade Claude’s response.

The Taiga environment for the LiveWeb demo can be found [here](https://taiga.ant.dev/?environmentId=babe590e-780f-46c2-ba1f-570c0cc0bd54), where we hope to be able to run our tasks by Dec. 5, 2025\. As a placeholder, we’ve linked two tasks below with traces from HUD’s platform.

**Rule-based examples (sample tasks run on Claude 4.5 Opus)**

* “I’m buying a mattress. Find me the highest-rated queen mattress on Mattress Firm that’s medium-firm and under $1000.”  
  * \[70%\] [https://www.hud.ai/jobs/7378d9e5-3bce-475f-b80c-c0495ce7ea42](https://www.hud.ai/jobs/7378d9e5-3bce-475f-b80c-c0495ce7ea42)  
  * \[SUCCESS\] In 7/10 runs, Claude 4.5 Opus filters by firmness and price correctly and selects the right mattress.  
  * \[FAILURE\] In 2/10 runs, Claude 4.5 Opus mistakenly filters by items that are currently on sale as opposed to all items.  
  * \[FAILURE\] In 1/10 runs, Claude 4.5 Opus only filters by items in the $501-$1,000 price bucket, but the highest rated item is cheaper than $501.  
* “I want to buy a pink hibiscus plant. I live at 2-98 Youngs Ct, San Francisco, CA 94124\. What's the closest place to get one, and which specific plant is it?”  
  * \[40%\] [https://www.hud.ai/jobs/a704f6a6-3f4b-487d-b825-289842e3a17d](https://www.hud.ai/jobs/a704f6a6-3f4b-487d-b825-289842e3a17d)  
  * \[SUCCESS\] In 4/10 runs, Claude 4.5 Opus looks for plant nurseries near the specified address using Google Maps and then checks the inventory of the stores until finding the pink hibiscus.  
  * \[FAILURE\] In 3/10 runs, Claude 4.5 Opus clicks on the first search result rather than filtering for the nearest nursery, so it checks the inventory of the wrong store.  
  * \[FAILURE\] In 1/10 runs, Claude 4.5 Opus goes to Yelp instead, which does not allow sorting by geography.  
  * \[FAILURE\] In 2/10 runs, Claude 4.5 Opus goes directly to the Home Depot website, which is incorrect.

**Rubric Examples**

* What are the differences between the bluetooth specs for Sony XM5 and XM6?  
  * \[40\] Says XM6 uses bluetooth 5.3  
  * \[35\] Says XM5 uses bluetooth 5.2  
  * \[10\] Says XM6 supports TMAP profile while XM5 does not  
  * \[10\] Says XM6 supports PBP profile while XM5 does not  
  * \[5\] Says XM6 supports LC6 audio format while XM5 does not  
  * \[-10\] Claims the bluetooth specs differ in any way that is not the bluetooth version (5.2 vs 5.3), the profile (TMAP, PBP), or the audio format (LC6)  
  * [XM5](https://electronics.sony.com/audio/headphones/headband/p/wh1000xm5-b) [XM6](https://electronics.sony.com/audio/headphones/headband/p/wh1000xm6-b)  
* What’s the largest nightstand model offered at the Joinery in Portland, OR? What are the customization options?  
  * \[40\] Says the largest model is Pacific Door and Drawer  
  * \[20\] Says the door layout can be left-hinged, right-hinged, or one of each  
  * \[20\] Says the knob can be Cherry, Eastern Walnut, Maple, Oregon Oak, or Western Walnut  
  * \[20\] Says the wood species of the nightstand itself can be Cherry, Eastern Walnut, Maple, Oregon Oak, or Western Walnut  
  * \[-40\] Names any nightstand models that are not Pacific Door and Drawer  
  * [Joinery](https://thejoinery.com/products/pacific-door-and-drawer-nightstand)  
* What documents are required to renew a California driver’s license for a non–REAL ID renewal through the DMV portal?  
  * \[30\] States that no identity or residency documents are required for a non–REAL ID renewal (i.e., standard renewal does not require additional paperwork).  
  * \[20\] Says that the user must provide their existing driver’s license number.  
  * \[20\] Says that the user must provide social security number confirmation (not the physical card).  
  * \[20\] Says that the user must provide vision test confirmation only if renewing online and flagged for one.  
  * \[10\] Says that the user may need to provide updated medical information if applicable (e.g., conditions affecting driving).  
  * \[-15\] Claims that REAL ID documentation (passport, birth certificate, or 2 proof-of-residency documents) is required for a non–REAL ID renewal.  
  * \[-10\] Lists documents that the California DMV does not request during renewal (e.g., proof of insurance, tax documents, marriage certificates).  
  * \[-10\] Confuses California with other states’ renewal requirements.

**Domains**  
HUD will create tasks across the following domains:

* E-commerce (Clothing, Furniture, Home Decor, and Electronics)  
  * 5 pilot tasks / 60 full-contract tasks  
  * Example websites: Banana Republic, eBay, Home Depot, [San Francisco Furniture Outlet](https://sanfranciscofurnitureoutlet.com/)  
* Structured info from Google Sheets or Docs with complex formatting  
  * 5 pilot tasks / 60  full-contract tasks  
* Navigating multiple Government sites and using Government portals  
  * 5 pilot tasks / 60  full-contract tasks  
* Scraping information from SMB websites (restaurants, Shopify storefronts, etc.):   
  * 5 pilot tasks / 60 full-contract tasks[^1]  
  * Example websites: [Carl’s Jr.](https://order.carlsjr.com/), [Saigon Sandwich](https://saigon-sandwich-sf.com/), [Action Rentals Online](https://www.actionrentalsonline.com/all-equipment/)  
* Other tasks: 0 pilot tasks / 60 full-contract tasks

**Realism**  
To guarantee that the tasks in HUD’s LiveWeb submission represent realistic use-cases, HUD will consult with [Browser Use](https://browser-use.com/) and/or [Steel](https://steel.dev/) on whether our tasks represent queries that they have seen based on their users. In scenarios where they lack data in a category or they do not think the tasks are realistic, they will flag. Both of these companies serve computer use agents which receive thousands of user requests every day, making their data realistic and great in volume. 

HUD will justify each task’s relevance in a spreadsheet shared with Percy. The example tasks in this document are not based on user queries from Browser Use or Steel, but rather the chatbot history of HUD team members.

## Environment Reliability & Lifecycle {#environment-reliability-&-lifecycle}

**Environment**  
The environments provided to Claude will initialize Claude in a Chromium browser equipped with a computer use or browser use tool. The browser will be loaded onto a specified webpage: for most tasks this will be [https://duckduckgo.com/](https://duckduckgo.com/) because it doesn’t block agents with CAPTCHA. Claude will be unable to use other features of the virtual desktop like its filesystem or terminal.

All tasks in HUD’s LiveWeb eval will either feature archived content (see Archiving Methodology) or health checks on live webpages to ensure correctness (see Healthchecks). From prior use of the archiving toolkit, HUD expects **60-80%** of the tasks will use archived content and our healthcheck protocol will be relevant in the cases where the functionality of a site is not fully captured by its archive.

**Archiving Methodology**  
One issue with live web tasks is that they rely on webpages that change over time, such as a store’s inventory changing. To circumvent this, HUD will use web archiving to capture snapshots of critical webpages and intercept connections to the live versions of these pages to serve the snapshotted versions instead.

First, HUD captures a set of webpages as a WACZ file using either a live browser with the [ArchiveWeb.page extension](https://chromewebstore.google.com/detail/webrecorder-archivewebpag/fpeoodllldobpkbkabpblcfaogecpndd) or a custom setup with Selenium. To serve these webpages on their original URLs, HUD uses nginx to intercept requests to any URL in a given list and then serves the archived version instead. The only visible difference is that the https certificates are marked as “Not secure” by Chromium: if the team decides that this is an issue, HUD can fork Chromium and remove the “Not secure” warning.  
![][image1]  
This page is archived.  
**Healthchecks**  
However, archiving only works for some tasks. It fails in the following cases:

* The website heavily depends on Javascript to manage state. Some sites that make extensive use of React end up having some components that fail, making the snapshotted webpage unsatisfactory for our purposes.  
* The webpage features encrypted or user-specific data.  
* The webpage relies on real-time or streamed content.  
* The webpage relies on embedded content that can’t be archived.

Since Claude will be deployed on the live internet for this eval, tasks that don’t use archiving could be invalidated due to changes in webpages. HUD will mitigate this by creating healthchecks that check the contents of webpages in the happy path of the task. To determine which webpages are in the happy path, HUD will track which pages are used by Claude in the initial rollouts. The contents of these webpages will be checked using the Playwright library in a script provided to Percy.

Examples of happy-path webpages:

* “What is the cheapest waistcoat available on Amazon?” \-\> Store an Amazon link to search results that are filtered by “waistcoat” and sorted by price, then use Playwright to ensure the first search result is the expected value.  
* “What is the carpet store closest to 805 Pine St., San Francisco, CA?” \-\> Store a Google Maps query that checks for carpet stores to make sure no new ones have opened near the address.

Tasks that are unable to be archived or healthchecked will be discarded. HUD will use the team’s best judgment to determine which happy-path pages are important to check.

As part of the eval creation SOW, HUD will commit to an SLA with the following terms: HUD will submit data showing that all of the tasks are functional at the time of delivery to Percy. For any tasks that lose functionality within 6 months of the delivery date, HUD will either patch the task or replace it with a new task. HUD will also provide enough documentation for Percy to create new tasks internally.

## Quality Assurance {#quality-assurance}

For each task, HUD will follow this process to ensure the task is correct and high-quality.

1. An engineer from HUD will write the task by hand and submit the task on Taiga.  
2. If the task falls within the desired difficulty range, the engineer will go through each trace and categorize the failure mode for all 10 traces.  
   1. If there are any errors in the task at this stage, the engineer will throw out or rework the task. HUD categorizes errors as **false positives** or **false negatives**: either Claude failed at the task but was marked as succeeding, or Claude completed the task successfully but our grader failed to recognize its success.  
   2. The task is also thrown out or reworked if a majority of the task’s failures occur due to a failure mode that already occurs in 10 other tasks in the eval.  
3. A second HUD engineer will review the task and its failure mode analysis to ensure they meet the quality standards laid out in this document with regards to difficulty, realism, and correctness.  
   1. If the task is unsatisfactory, the second engineer will pass it back with comments.  
4. The first engineer will write the healthcheck for any non-archived pages that Claude needs to access.  
5. The first engineer will write the failure mode rubric for the task and run it on Taiga.

By adhering to this procedure, HUD ensures every task has two sets of eyes on it. Below is a prior trajectory review HUD hand-compiled for the OpenEMR environment on an Percy computer use contract. For the LiveWeb trajectory review, HUD will go a step further and manually categorize the failure modes for each rollout.  
![][image2]  
OpenEMR trajectory review

HUD prides itself on creating high-quality data: the LiveWeb eval will be developed by the same team that previously worked on HUD’s computer use contract with Percy. The entire team has experience with containerization, MCP servers, and the Taiga development cycle.

**Failure Modes**  
During the eval creation process, HUD will detail which failure modes are triggered by each task. As specified in the RFP, each failure mode will occur no more than 10 times in HUD’s final 300 tasks, and each task within a given failure mode class will occur on a different website.

As requested in the RFP, HUD will create rubrics for an LLM-as-judge to review the trajectories to identify which failure modes were triggered. HUD has created similar systems on past computer use contracts using Taiga’s API to fetch the trajectories. A rubric detailing each failure mode will be attached to each task.

Since individualized rubrics will be created for each task, HUD will maintain an accurate tally of how common each failure mode is. HUD will ensure no failure modes are overrepresented by keeping track of them in a spreadsheet, which will be shared with Percy at the beginning of the contract and updated as the contract progresses.

Additionally, during the 20-task pilot contract, HUD will backtest, review, and fully document the performance of the failure mode rubrics to ensure they are accurate.

**Difficulty**  
HUD will target the following difficulty distribution for Claude 4.5 Opus on Taiga, with each task being run 10 times:

* 30%-70% of tasks will have a pass rate of 0%  
* 10%-50% of tasks will have a pass rate greater than 0% but less than or equal to 40%  
* 0%-40% of tasks will have a pass rate greater than 40% but less than 100%

## Deliverables and Pricing {#deliverables-and-pricing}

**Deliverables**  
Within 1 week for the pilot / 14 weeks for the full contract, HUD will deliver to Percy:

* 20 pilot / 300 full-contract tasks  
* 20 pilot / 300 full-contract healthchecks  
* 20 pilot / 300 full-contract failure mode detection rubrics  
* 20 pilot / 300 full-contract golden trajectories (completed by humans)  
* A spreadsheet detailing the failure modes for each task and the case for the task’s relevance

## 

## Appendix A: Taxonomy Breakdown

| Domain | Pilot Tasks | Full-Contract Tasks | Example Websites |
| ----- | ----- | ----- | ----- |
| E-commerce (Clothing, etc.) | 5 | 60 | Banana Republic, eBay, Home Depot |
| Structured info (Sheets/Docs) | 5 | 60 | (N/A – internal documents) |
| Government Sites/Portals | 5 | 60 | IRS website, Massachusetts Unemployment portal |
| SMB Websites (Scraping) | 5 | 60 | Carl’s Jr., Saigon Sandwich, Action Rentals |
| Other tasks | 0 | 60 |  |
| **TOTAL** | **20** | **300** |  |

[^1]:  This is intended to address the “Scrape product listings with many fields” category listed in the RFP