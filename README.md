# ZIQI Vibo

**[Download ZIQI-Vibo.zip](https://github.com/BEIzzI-awa/ziqi/releases/latest/download/ZIQI-Vibo.zip)**　·　[中文说明](README.zh-CN.md)　·　[See the sample](demo/END-CARD.md)

零散的想法，照常说。ZIQI Vibo 结合前文理清要求，Codex 在同一轮交付。你不用先写提示词，也不用再发一遍。

**Say it as it comes to you.** ZIQI Vibo uses the conversation and the work in view to make sense of a rough note. Codex delivers the result in the same turn, with no prompt to polish or send back.

One Codex skill for English and Chinese.

## Why ZIQI Vibo?

In a Chinese legend, [Zhong Ziqi](https://wlt.hubei.gov.cn/bmdt/ztzl/zshb/201911/t20191121_1363605.shtml) heard the mountains and rivers Boya pictured as he played the qin, a traditional Chinese zither. That’s the kind of listener we had in mind.

**Vibo** brings together *voice* and *vibe*. Say what comes to mind, even mid-thought. ZIQI Vibo uses the conversation to work out what you mean so Codex can act on it.

## Try one spoken edit

1. Download and extract **ZIQI-Vibo.zip**. In Codex, open the **ZIQI Vibo** folder containing this README and start a new chat. Use a client with local skills and voice or dictation. If you already have `voice-intent` installed, avoid loading a second copy.
2. The [sample draft](demo/END-CARD.md) is the ending of a 12-second product film. The first nine seconds are locked. The last piano note lands at 11.5 seconds. The current line starts with “We’re exploring a way for you to tell AI what you have in mind…”
3. Say this and submit once if your client requires it.

> I'm dictating. Keep the opening. The end card still sounds like a rough draft. Make it shorter and land it on the last piano note. Just the line and timing.

**Example result**

> **Say it. See it take shape.**  
> 9.0s — “Say it.”  
> 11.5s — Reveal “See it take shape.” on the final piano note.

This is a writing and timing exercise. There are no audio or video files in the kit. When you work on an actual project, Codex needs access to the relevant material and tools.

## Use it in your own project

**With Codex** — Open your destination project, point Codex to the extracted ZIQI Vibo folder and ask once.

> Install ZIQI Vibo from this folder in the current project only. Stop if a skill named voice-intent already exists. Review manage.py, install and verify the skill. Leave existing project rules and personal settings alone.

**By hand** — The [skill](skills/voice-intent/) keeps its original ID, `voice-intent`, for compatibility. The repository holds it under `skills/voice-intent/`. The trial ZIP uses `.agents/skills/voice-intent/`. Copy just that folder into the project's `.agents/skills/` if the name is free. Show hidden folders if needed. No Python is required to try the demo or copy the skill.

**Updating an existing project** — If you installed with the helper, use the original kit to verify and uninstall that copy before installing this one. Keep any edits you made. For a manual install, back up the existing skill folder first.

**Optional helper** — Run these commands from the extracted kit with Python 3.9 or later. Replace the sample path with the path to an existing project. On some systems use `python3`.

```sh
python manage.py install "path/to/project"
python manage.py verify "path/to/project"
```

Keep the kit for removal. The helper adds the two skill files and a receipt at `.agents/.voice-intent-install`. It checks common local paths for conflicts and verifies an existing installation before making changes. Check the Codex skills list for duplicates from other sources.

**Check it** — Open a new chat in the project and look for **ZIQI Vibo** (skill ID `voice-intent`). Restart Codex if the list is stale. To invoke it deliberately, select the skill in the same message or use `$voice-intent` where supported.

## When does it run?

- **The trial folder** includes a short [project rule](demo/AGENTS.md). It requests the skill when the host signals speech or you identify your current input as dictation. Say “I'm dictating” when voice input arrives as plain text. Otherwise, you can leave those words out.
- **A standard install** leaves project and personal instructions alone. Codex can select the skill by meaning. Automatic selection depends on the client, available context and model. A transcription can be indistinguishable from typed text.
- **Optional project rule** — If you want the same voice behavior, review the trial rule. Append only the block between `<!-- voice-intent:begin -->` and `<!-- voice-intent:end -->`, including the markers, to your project's `AGENTS.md`. Keep existing content. Skip this if the block exists, rules conflict or `AGENTS.override.md` takes precedence. Start a new chat. Shared project rules affect other contributors.

ZIQI Vibo works with the transcript Codex receives. It leaves the original text intact and adds no separate account, recording service or background process. Codex handles speech and model access as usual. Requests for discussion, a draft or exact wording keep that scope. The skill grants no new permissions.

## Remove it

Close the demo if that's all you used. If you opted into the voice rule, remove just the marked block. For a manual installation, remove only the unchanged folder you added. For a helper installation, run this from the same kit.

```sh
python manage.py uninstall "path/to/project"
```

The helper stops if the installation record or files don't match. Review any changes before removing them.

[Codex skills](https://learn.chatgpt.com/docs/build-skills) · [Project instructions](https://learn.chatgpt.com/docs/agent-configuration/agents-md)
