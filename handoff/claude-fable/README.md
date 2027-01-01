# Handing gemini-nogo to Claude Fable

## Definitions and notation

**Claude Code** is the application that works with a folder on your computer. **Fable** is the model you select in it. **PowerShell** is the Windows command shell. A **repository** is the project stored by Git. A **clone** is a separate local copy. A **commit** identifies one saved revision. The **root** is the folder containing the project's main README.md. The **handoff** consists of this guide, the [brief for Fable](HANDOFF.md), a [starting message](START.txt) and a [local checker](verify.py). A **ZIP** collects copies of the files. Its **SHA-256 checksum** is a fingerprint that lets you detect a change in the archive.

In the command boxes, type one line at a time in PowerShell. A dollar sign introduces a variable for this window. A dot followed by a backslash means the current folder. A double dot means the parent folder. A vertical bar passes the result to the next command. Commands beginning with a slash belong in Claude Code. A nonzero exit status means a program reported failure. Stop at the first failure and read its message.

## 1. Open the project

Use **one** of the two routes. Your existing checkout is the shortest route on the original computer. Both routes require Git and Python 3.10 or newer. Neither route requires the scientific software to read or verify the supplied publication.

### Existing checkout on this computer

~~~powershell
Set-Location -LiteralPath 'D:\Developer\github\gemini-nogo'
git status --short --branch
git rev-parse HEAD
~~~

If there are edits, keep them in place and use the fresh-copy route below. The verification program expects the handoff commit immediately after the scientific revision 42a59d5.

### Fresh copy

Start in a writable folder without a subfolder named gemini-nogo-fable. Use a short parent path on Windows because one of the original source documents has a long filename.

~~~powershell
git clone -c core.longpaths=true --single-branch --branch main https://github.com/once-ere/gemini-nogo.git gemini-nogo-fable
Set-Location -LiteralPath .\gemini-nogo-fable
$handoff = git log -1 --format=%H --diff-filter=A -- handoff/claude-fable/HANDOFF.md
if (-not $handoff) { throw 'The handoff commit was not found.' }
git switch -c fable-review $handoff
Add-Content -LiteralPath .git/info/exclude -Encoding ascii -Value @('', '/build/', 'target/', '__pycache__/')
~~~

This creates a local review branch at the published handoff even if main has advanced. The original computer's .gitignore excludes itself. The last command keeps temporary output out of this clone's Git status without changing the shared repository. Run these setup steps just once per fresh copy.

## 2. Verify the handoff

~~~powershell
git --version
python --version
python -B handoff/claude-fable/verify.py
if ($LASTEXITCODE -ne 0) { throw 'Handoff verification failed.' }
~~~

The last line of the checker should say **PASS handoff** followed by your commit identifier. The checker confirms the scientific baseline, 638 registered names, 3,916 expressions, 257 PDFs and 150 pairs of build guides. It checks the example equations against 4,578 saved numerical rows. It uses the Python standard library and Git. It does not contact a model, rebuild the publication or interpret the science for you.

If Git reports changes, use a fresh copy. If the parent commit is missing, use the full clone command above. If Python cannot be found, install Python with the command available on your search path and reopen PowerShell. Use the same PowerShell window and project root for the remaining steps.

## 3. Select Claude Fable

Check whether Claude Code is already installed.

~~~powershell
Get-Command claude -ErrorAction SilentlyContinue
~~~

If that prints a command, launch it from the project root.

~~~powershell
claude --version
claude --model fable
~~~

If it prints nothing, either use the local executable below or follow Anthropic's [installation and sign-in guide](https://code.claude.com/docs/en/quickstart). The model selection command follows Anthropic's [model configuration instructions](https://code.claude.com/docs/en/model-config). The alias can resolve to different versions as the service changes.

### Local executable on the original Windows computer

This checkout has a locally tested Windows x64 executable in the ignored build directory. It is outside the published project. A new checkout does not include it. To obtain the same version in a fresh copy, use the following optional command if Node.js and its npm package manager are installed. This downloads the two packages locally and disables their installation scripts. See the [official setup documentation](https://code.claude.com/docs/en/setup).

~~~powershell
npm.cmd install --prefix build/fable-cli --ignore-scripts --no-audit --no-fund --no-save --package-lock=false @anthropic-ai/claude-code@2.1.358
~~~

Run these checks before launching the local executable. The ampersand tells PowerShell to run the program stored in the variable. This route is specific to Windows x64.

~~~powershell
$program = '.\build\fable-cli\node_modules\@anthropic-ai\claude-code-win32-x64\claude.exe'
$signature = Get-AuthenticodeSignature -FilePath $program
if ($signature.Status -ne 'Valid' -or $signature.SignerCertificate.Subject -notmatch 'Anthropic') { throw 'Check the publisher before starting Claude.' }
& $program --version
& $program --model fable --help
~~~

The tested executable prints **2.1.358 (Claude Code)** and lists the model option. To begin the interactive session yourself, run the next line.

~~~powershell
& $program --model fable
~~~

## 4. Give Fable the project

1. Sign in if prompted. Verify the folder shown by Claude Code before trusting it. Review the original source records, including the saved email, before permitting an external model to read project files.
2. Enter **/status** in Claude Code. Check that the active model is Fable. If it is different, enter **/model** and choose Fable if offered. If your account does not offer it, stop here and check access with your provider. Model selection and availability depend on the account. [Anthropic model configuration](https://code.claude.com/docs/en/model-config)
3. Open [START.txt](START.txt), copy its entire contents and paste them into Claude Code. The message names the brief and the verifier. You do not need to paste the repository, upload the ZIP or provide an access token in the conversation.
4. Check that Fable reports the same commit identifier you saw in step 2 and identifies what remains outside the recorded manual review. Decide separately whether to authorize publication of any new work.

## Optional local archive for another computer

Run the following from the verified checkout before editing. The ZIP and its checksum stay under the ignored build folder. This produces a portable copy of every file in the handoff commit, including the original evidence and the handoff documents. It excludes Git history and installed tools.

~~~powershell
python -B handoff/claude-fable/verify.py --export
if ($LASTEXITCODE -ne 0) { throw 'Archive verification failed.' }
$revision = git rev-parse --short=12 HEAD
$archive = "build\gemini-nogo-$revision.zip"
$expected = (Get-Content -LiteralPath "$archive.sha256" -Raw).Split(' ')[0]
if ((Get-FileHash -Algorithm SHA256 -LiteralPath $archive).Hash -ne $expected) { throw 'Archive checksum mismatch.' }
Get-Item -LiteralPath $archive
~~~

Expect **PASS all** followed by the file count and a final **PASS handoff**. The program compares every decompressed file with its Git object. It keeps the original line endings when exporting from Windows. If an archive with the same name differs, the checker stops and preserves it. Use the fresh-copy route for an independent export. For offline reading, copy both files together, check the checksum against the one on the original computer and extract the ZIP into an empty folder with a short path. For the full Git checks and an editable session, use the clone route in step 1.

## What was tested

The publication checks were run on the original Windows computer. The checkout verifier and archive comparison were tested in a clean clone. The local signed Claude Code executable was checked with its version and help options. The model launch, account sign-in, model entitlement and receipt of the message require your interactive session. No files were submitted to Anthropic as part of preparing this handoff.
