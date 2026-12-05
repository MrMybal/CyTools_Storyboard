<table width="100%">
  <tr>
    <td width="300" align="left" valign="top">
      <a href="https://mrmybal.github.io/CyTools_Storyboard/">Website</a><br>
      <a href="https://mrmybal.github.io/CyTools_Storyboard/Documentation.html#/en/overview">Documentation</a><br>
      <a href="https://github.com/MrMybal/CyTools_Storyboard">GitHub</a><br><br>
      <sub>README</sub><br>
      <a href="README.md">English</a> · <a href="README.fr.md">Français</a>
    </td>
    <td width="400" align="center" valign="middle">
      <a href="https://mrmybal.github.io/CyTools_Storyboard/"><img src="app/assets/branding/logo.png" alt="CyTools Storyboard logo" width="128"></a>
    </td>
    <td width="300" align="right" valign="top">
      <p><sub>Application license</sub><br><a href="LICENSE"><strong>GPL-3.0-only</strong></a></p>
      <p><sub>Application version</sub><br><a href="https://github.com/MrMybal/CyTools_Storyboard/releases/latest"><strong>0.2.8</strong></a><br><strong>EXPERIMENTAL</strong></p>
      <p><a href="https://github.com/MrMybal/CyTools_Storyboard/releases/latest"><strong>Download</strong></a><br><sub>Windows x64 · Linux x64</sub></p>
    </td>
  </tr>
</table>

<h1 align="center">CyTools Storyboard</h1>

## CyInstaller releases

Windows setup and Linux packages are published in [GitHub Releases](https://github.com/MrMybal/CyTools_Storyboard/releases/latest). Use the complete portable ZIP for a movable copy. Updates opens the CyInstaller engine belonging to this copy. GitHub mode verifies release assets over HTTPS using SHA-256. Keep a backup of data when adopting a fresh managed copy.

The Windows setup and Linux `.run` suggest a folder named `CyTools_Storyboard`. For a per-user install, the default is `%LOCALAPPDATA%\Programs\CyTools_Storyboard` on Windows and `~/.local/opt/CyTools_Storyboard` on Linux. The installer lets you choose another available directory you can write to. The `.deb` uses paths managed by APT and stores working data in the user's XDG data directory.

If a previous installation occupies the target or you want to move a managed installation, close the app and back up your settings and data outside the program folder. Use that installation's uninstaller, keep your data, then run setup in an available directory and restore the backup. Keep the `_cyinstall/` directory with a portable copy when moving it.


Arrange timed panels, develop the camera and stage a shot in 3D. Carry references and dialogue into images, animatics and compatible film workflows. For directors, storyboard artists and creators preparing a film or a generated sequence.

> **EXPERIMENTAL · 0.2.8**
>
> Windows and Linux x64 builds are available for evaluation. Backend coverage varies by platform. Read the [version notes and known limitations](VERSION.md).

[![Storyboard workspace · reference library, timed panels, inspector and timeline.](website/assets/showcase/board.webp)](website/assets/showcase/board.webp)

*Storyboard workspace · reference library, timed panels, inspector and timeline.*


## The application

### Board & timing

Arrange panels into sequences, set their duration and transitions, and keep shot notes alongside the picture. Each panel can carry dialogue, action, camera and sound directions.

### 3D staging

Stage shots with shapes, meshes and posable mannequins. Work with shot cameras, start/end positions and character poses, then reuse the set across panels.

[![Layout workspace · mannequin, shared set and shot cameras.](website/assets/showcase/layout.webp)](website/assets/showcase/layout.webp)

*Layout workspace · mannequin, shared set and shot cameras.*


### Reference images

Import reference pictures or prepare images with a compatible Qwen-Image workflow. A private ComfyUI engine or a configured external ComfyUI performs the generation. Keep the recipe with each accepted image.

[![Images workspace · a shot picture and its generation settings.](website/assets/showcase/images.webp)](website/assets/showcase/images.webp)

*Images workspace · a shot picture and its generation settings.*


## Features

- **Board:** timed panels, sequences, transitions, inspector, undo/redo and autosave.
- **Shot direction:** action, framing, lenses, camera moves, dialogue, delivery, sound/music notes and linked references.
- **Staging:** shared 3D sets, meshes, posable mannequins, shot cameras, poses and movement; 2D drawing is also available.
- **Images:** imports or compatible Qwen-Image/ComfyUI generation, with recipes retained for accepted pictures.
- **Exports:** contact sheets, scripts, animatics, MiniMax H3 film handoffs and CyTools_MiniMaxH3 workflows. H3 inference belongs to the receiving application.

**Desktop and automation:** English is the default interface language; French is selectable in Options. Save/load generation configurations, follow copyable application logs and use the declared operations through the CLI or MCP. The [manual](https://mrmybal.github.io/CyTools_Storyboard/Documentation.html#/en/overview) describes the real parameters and output contracts.

---

## Installation

Releases include builds for **Windows x64** and **Linux x64**. Each portable ZIP includes its private Python runtime and base UI/media dependencies. Models and optional heavy engines are separate downloads.

1. [Download CyTools Storyboard 0.2.8](https://github.com/MrMybal/CyTools_Storyboard/releases/download/v0.2.8/CyTools_Storyboard-0.2.8-win-x64-portable.zip).
2. Extract the complete ZIP into a writable folder. Keep `app/` and `runtime/` beside the launcher.
3. Open **CyTools_Storyboard.exe**. Use the installation/model workspace for the components you need; review each component licence and any provider access conditions before download.

No machine Python is needed just to open the portable application. Source setup and some optional engine installers require additional tools such as Git. Keep the full release folder; the standalone `.exe` or an `app` update ZIP alone is not a complete installation.

The application is experimental. The packaged launcher was checked on Windows x64 and Ubuntu 24.04 under WSL 2. The 3D view requires OpenGL 3.3. Local image generation needs its separate compatible GPU engine and model weights. H3 export prepares a handoff; this application does not run MiniMax H3 inference itself. Qwen-Image licences differ, including non-commercial variants.

### Updates and data

For an existing compatible installation, use its Updates page and the matching application update package. Keep `data/`, installed engines and models. An update for another runtime ABI must not be forced. If the required runtime changes, use the complete portable release in a separate folder and follow the migration instructions.

## Source, build and required libraries

<details>
<summary>Windows source setup and optional build tools</summary>


Use Python **3.11** for the base source environment. Git is needed for cloning and pinned Git requirements. Building the launcher needs the MSVC x64 Build Tools; use a developer command prompt.

```powershell
git clone https://github.com/MrMybal/CyTools_Storyboard.git
cd CyTools_Storyboard
py -3.11 -m venv runtime\python
runtime\python\Scripts\python.exe -m pip install "app/packages/cytools_core-0.15.1-py3-none-win_amd64.whl"
runtime\python\Scripts\python.exe -m pip install --find-links app/packages -r app\requirements.txt
powershell -File app\build_launcher.ps1
.\CyTools_Storyboard.exe
```

The exact base requirements are in [app/requirements.txt](app/requirements.txt). Engines use their own environments and model catalogues; installing the base environment does not install them. Follow the [developer setup](app/README.md) for the detailed build and optional components.

</details>

---

## License

**CyTools Storyboard is licensed under [GPL-3.0-only](LICENSE).** CyToolsCore, CyUI and CyDoc remain MIT components; their licences do not change the application licence. Optional engines, plugins and model weights retain their own terms.

### Main components and third-party libraries

| Library · source | License · terms | Use / scope |
| --- | --- | --- |
| [CyToolsCore 0.15.1](https://github.com/MrMybal/CyToolsCore) | [MIT](LICENCES/CyToolsCore-MIT.txt) | SDK/runtime: jobs, sessions, resources, CLI and MCP. |
| [CyMCPSDK 0.7.5](https://github.com/MrMybal/CyMCPSDK) | [MIT](LICENCES/CyMCPSDK-MIT.txt) | Native CLI, JSONL, HTTP and MCP. |
| [CyUI 1.2.0](https://github.com/MrMybal/CyUI) | [MIT](LICENCES/CyUI-MIT.txt) | Selected bundled Python UI modules. |
| [CyDoc 0.1.0](https://github.com/MrMybal/CyDoc) | [MIT](LICENCES/CyDoc-MIT.txt) | Bundled offline reader; Node/npm are authoring/build tools only. |
| [Dear ImGui / imgui-bundle](https://github.com/pthom/imgui_bundle) | [MIT + component notices](https://github.com/pthom/imgui_bundle/blob/main/LICENSE) | Desktop renderer and its bundled native components. |
| [CPython 3.11](https://www.python.org/) | [PSF + component notices](https://docs.python.org/3.11/license.html) | Private runtime included in the Windows portable archive. |
| [ModernGL / glcontext / trimesh](app/requirements.txt) | [MIT](LICENCES/SOURCES.txt) | 3D staging, viewport and mesh handling. |
| [NumPy / Pillow](app/requirements.txt) | [BSD-3-Clause / MIT-CMU](LICENCES/SOURCES.txt) | Arrays and image rendering. |
| [imageio / imageio-ffmpeg / FFmpeg](https://github.com/imageio/imageio-ffmpeg) | [BSD-2-Clause; bundled FFmpeg GPL-3.0](LICENCES/SOURCES.txt) | Animation/control video and animatic export; retain the actual FFmpeg build notices. |
| [ComfyUI / PyTorch](app/engines.json) | [GPL-3.0 / BSD-3-Clause](LICENCES/SOURCES.txt) | Optional downloaded image engine. Qwen-Image weights use research or Apache terms depending on the model. |

This table indexes the main components; it does not replace their complete transitive notices. Retain [LICENCES/](LICENCES/), [app/licenses.json](app/licenses.json), the licences beside installed packages and the notices in each optional engine/model. CUDA libraries, when installed, also retain NVIDIA’s terms.

## References and links

- [Documentation](https://mrmybal.github.io/CyTools_Storyboard/Documentation.html#/en/overview)
- [Website](https://mrmybal.github.io/CyTools_Storyboard/)
- [Source repository](https://github.com/MrMybal/CyTools_Storyboard) · [Releases and checksums](https://github.com/MrMybal/CyTools_Storyboard/releases)
- [Issue tracker](https://github.com/MrMybal/CyTools_Storyboard/issues) · [Version notes](VERSION.md)
- [Developer setup](app/README.md)

<details>
<summary><strong>AI Usage</strong></summary>

- [Start here: project agent guide](app/AGENTS.md) — product rules and important files.
- [Operations and AI integration](app/Documentation/DocAI.md) — actual tool contracts and task usage.
- [Build this application](app/README.md) — source setup and application-specific commands.

</details>


## Native AI communication

CyToolsCore **0.12.0** uses **CyMCPSDK 0.7.5** for native CLI, JSONL, HTTP and MCP. Discover all effective options with `ai_communication_status` (`includeOperations: true`). Export wanted task results before cleanup. This first migration requires the full Windows package; application-only updates are for installations that already have the native runtime.

Source-build dependency: `app/packages/cytools_core-0.15.1-py3-none-win_amd64.whl`. See [developer instructions](app/README.md) for native builds.


## Local MCP access

Core **0.12.0** embeds native CyMCPSDK commit **`34d4bca`**. From the Tool root, start
the local service explicitly:

```powershell
runtime/python/Scripts/python.exe app/tool.py --data-dir data/jobs serve --port 8766
```

Free is the initial profile: connect using only `http://127.0.0.1:8766/mcp`. All exposed
operations are callable without a token or additional transport approval. Arguments,
licence acceptance and explicit destructive-action confirmations remain business rules.
The portable API is at `/v1`; the listener binds only to 127.0.0.1.

Missing choices migrate to Free; explicit profiles are preserved. Use the server option
`--access-profile free`, `--access-profile local_controlled`, `--access-profile token_only`
or `--access-profile protected_access`. Local controlled applies host-selected permissions.
Token only and Protected require a valid token; Protected retains credential permissions.
With the command above, the choice persists in `data/jobs/communication.json`. Restart
the service to change the active profile. CLI/embedded and chat-provider permissions
are unchanged. Use `ai_communication_status` with `includeOperations: true` for discovery.

Install the full Windows package for this native runtime update; app-only updates reject
the old runtime ABI. For a local source upgrade, install the bundled wheel:

```powershell
runtime/python/Scripts/python.exe -m pip install --no-deps app/packages/cytools_core-0.15.1-py3-none-win_amd64.whl
```

Export wanted task files before `cy_finish_task`. Task cleanup preserves original inputs,
installed models, conversations and persistent project documents.

## Shared models with CyModelHub

CyToolsCore 0.15.1 registers the application's detected local models with CyModelHub
in the background at startup. The application can read verified compatible weights at
their shared paths. Use Options to inspect or refresh the catalogue, or use
`model_hub_sync_status` and `model_hub_sync` through CLI/MCP. Install CyModelHub separately.

[CyEIP local and remote engines](app/Docs/EnginePeer.md).

[First steps in the offline manual](app/Documentation/Documentation.html#/en/overview/getting-started). In the application, press **F1** for local help.

## MCP discovery

Code Mode and the on-demand documentation index are enabled with CyToolsCore 0.15.1. Use `cy_tools_search` with `view: "documentation"`, `cy_resources_read` for the agent guide, and `cy_tools_execute` to chain operations. Use `--mcp-catalog direct` for clients using the previous tool names.
