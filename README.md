# Genealogy Helper

Shared free by American Youth Patriots Academy ([aypa.cc](https://aypa.cc/?from=gh1)).

**Build your family tree by talking with your own AI assistant.** This free helper works with Grok, Claude, ChatGPT, or any assistant that can read skill files or open a link you paste. It traces American and European families as far back as the records go, starting with the work already recorded in FamilySearch and checking it against original documents.

Copy this and paste it into your AI assistant:

```text
Read the SKILL.md here: https://github.com/kwilsonAYPA/genealogy-helper, and help me build my family tree as far back as the records go. Start by asking me 3 questions.
```

Answer as best you can. "I think my great-grandfather came from Yorkshire" is a fine place to start, and so is a photo of an old certificate or a family Bible page. You don't need to install anything to begin.

If your assistant can't open that link, give it the plain-text version: https://raw.githubusercontent.com/kwilsonAYPA/genealogy-helper/main/SKILL.md. You can also download this project and attach the files to your conversation.

## Getting started, step by step

1. **Make a free FamilySearch account.** Go to [familysearch.org](https://www.familysearch.org), click **Create Account** at the top right, fill in the form, and click the link in the confirmation email.
2. **Sign in to FamilySearch** in your own web browser. Click **Family Tree**, then **Tree**, and make sure you see yourself and your parents. If not, add yourself, your parents and grandparents. Living people stay private.
3. **Open your AI assistant** (Grok, Claude, ChatGPT or another) and paste the starter line from above.
4. **Follow its steps.** If your assistant can use a browser, it will ask you to sign in yourself on its screen. It never needs your password in the chat. If it can't, it will send you links to open in your own browser, and you copy back what you see.
5. **Answer its three questions** about your family. It begins with your parents and grandparents and works back, one generation at a time.

## What you get

- **Careful research.** Your assistant checks the generations closest to you first, then works backward through American records and, when a branch crosses the ocean, European archives. It helps read old handwriting and old dates, and looks at siblings, neighbors, and witnesses when a line stops.
- **An honest tree.** Every connection between a child and a parent is labeled by how well the evidence supports it, from proven to family memory.
- **One page that opens without internet.** Your assistant builds a file you can open in your web browser, with tabs for:
  - your family tree, showing each person's parents, the evidence, and the sources;
  - a timeline of your ancestors' lives;
  - a map plotting the places your family lived and the moves between them;
  - a family book you can print or save as a PDF.
- **A separate copy to share**, with living relatives' names removed.

You can look at an [example family](example/sample_family.json), which is completely invented, to see how the information is stored.

## How your files are kept

Your assistant saves your research in a folder called `my-family/` in your own working folder. Some chat assistants can't save files on your computer; in that case, your assistant can give you the notes to copy and keep.

You only need [Python 3](https://www.python.org/downloads/) to make the family page. The included tools use nothing beyond Python itself. Your assistant can run them for you if it is allowed to work on your computer. To try the invented family yourself, open a terminal in this project's folder and run:

```bash
python3 tools/build_page.py example/sample_family.json -o ./my-family/output/example.html
```

On some computers the command is `python` or `py`. Then open the resulting file in your web browser, such as Firefox or Safari.

## Install it as a skill

If your assistant supports skills, download this project (on the project page, choose **Code**, then **Download ZIP**) and unzip it. You can also hand your assistant this page and ask it to install the helper as a skill.

1. Make sure the folder you downloaded contains `SKILL.md`, `references/`, `tools/`, and `example/`. Name that folder `genealogy-helper`.
2. Copy the whole folder into your assistant's skills folder. For Claude Code, that is `~/.claude/skills/genealogy-helper`. Other assistants have their own skills folder or an option to upload a skill; follow that assistant's instructions.
3. Start a new conversation in a working folder of your own and say, "Let's make my family tree."

With Git, Claude Code users can install it in one step on a Mac or Linux:

```bash
git clone https://github.com/kwilsonAYPA/genealogy-helper ~/.claude/skills/genealogy-helper
```

## What this helper never does

- **It never researches living people.** It only uses the names and relationships you provide to connect you to earlier generations.
- **It never invents facts.** If a record doesn't answer a question, the question stays open.
- **It never scrapes FamilySearch.** No bulk downloading or automated collection of records.
- **It never edits the shared FamilySearch tree without your yes.** It shows you each proposed change, with the reasons and sources, and waits for your approval.

Old handwriting can be hard to read, and AI assistants sometimes make mistakes. Check important discoveries against the original record. Anything you share with an AI assistant is handled under that service's own privacy settings.

## A note about FamilySearch

FamilySearch is free to use for **personal, noncommercial** family history. Create your own account at [familysearch.org](https://www.familysearch.org/). **You sign in yourself**; never give your password to an AI assistant. The helper reads **one page at a time** at a person's pace and does **no bulk downloads**. If your assistant can't use your browser, it gives you links to open yourself. Please follow the [FamilySearch Terms of Use](https://www.familysearch.org/en/legal/terms).

## Credits

Adapted for American and European research from [genealogia-skill-do-felipe](https://github.com/pelifether/genealogia-skill-do-felipe) by Felipe (pelifether), which builds on two other open projects:

- [Genealogia Brasil](https://github.com/jotage0410/genealogia-brasil), by jotage0410 and contributors, for its archive research methods, levels of proof, and name tools.
- [paper-trail](https://github.com/nachoiacovino/skills/tree/main/skills/paper-trail), by Nacho Iacovino, for its interview, checks on unsuccessful searches, independent reading of documents, and search diary.

The original project's page was inspired by [Storigin](https://github.com/etienne0101/storigin).

This project is independent and is not connected to FamilySearch.

## License

Free to use, change, and share under the [MIT License](LICENSE).
