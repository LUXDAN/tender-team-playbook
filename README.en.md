# Tender Desk · [Open the workbench](https://tender-desk-luxdan.vercel.app/)

Use `$tender-team-playbook` with the original documents and addenda. Open **desk.html** in the generated kit for page images, translations, assignments, option reviews and print checks. Import project.json on the web for a text-based review. Export progress before changing devices. Full exports contain source text and internal notes. Share them only through approved channels.

**Walk into your next bid meeting knowing who owes what and which claims still need proof.**

[中文](README.md) · [Download ZIP](https://github.com/LUXDAN/tender-team-playbook/archive/refs/heads/main.zip) · [Try the three-round demo](examples/demo.md)

## Version 3 · Run the offline demo

With Python 3.10+ in the repository root, run:

~~~sh
python -m pip install -r requirements.txt
python scripts/build.py demo ../tender-demo
~~~

Open ../tender-demo/kit/desk.html. Use the dashboard to follow up with owners, team.xlsx to review assignments and compliance, the bilingual reader to compare page images with Chinese translations, and the meeting tab to explore dependencies, review options and export decisions. Keep the folder together. The interface is in Chinese. An AI assistant prepares translations and structured data. The local scripts render the kit. The single-file guide includes the templates and scripts. Attach it with the tender documents to an assistant that can read files and run Python.

## Try it without installing anything

Save [PLAYBOOK.md](https://raw.githubusercontent.com/LUXDAN/tender-team-playbook/main/PLAYBOOK.md) and attach it to a file-capable AI chat. The detailed instructions are in Chinese. Ask your multilingual assistant to respond in English.

> Follow the attached playbook and answer in English. Clause 4 requires support seven days a week and acknowledgement within 30 minutes. Plan A states only that support is available daily. Build the three tables and tell me what to request tomorrow.

|Output|Example|
|---|---|
|Assignment tracker|T01 · Service lead to request a written acknowledgement target from the provider.|
|Compliance matrix|R01 · Clause 4 remains unverified.|
|Parameter checks|P01 · Daily coverage stated. P02 · No written response time.|

If a supplier confirms a 45-minute target, flag a 15-minute gap. Keep the source and update the linked task. [Test the next amendment](examples/demo.md).

## Install for Codex

~~~sh
git clone https://github.com/LUXDAN/tender-team-playbook.git ~/.agents/skills/tender-team-playbook
~~~

On Windows, use the [PowerShell command](README.md). Start a fresh session and attach your RFP, amendments and scope.

> $tender-team-playbook Identify disqualification risks and deadlines. Build the three linked tables in English. Cite the source page for each requirement and list unreadable pages.

For a decision meeting, add candidate proposals and ask for a side-by-side review with open questions. After the meeting, attach the minutes and request a new version showing changed decisions. Before submission, check each claim against the final evidence and official forms.

Use approved environments for confidential documents. Keep real bids out of public issues. File export depends on your assistant. An authorized reviewer should verify the final submission.

Found a tricky clause? [Share a fictional example](https://github.com/LUXDAN/tender-team-playbook/issues) with the expected and actual results.
