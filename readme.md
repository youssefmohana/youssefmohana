<p align="center">
  <img src="assets/banner.svg" alt="Youssef A. Mehanna: computer vision, AI research and systems in Rust" width="100%">
</p>

<p align="center">
  <a href="https://scholar.google.com/citations?user=jB0tP34AAAAJ&hl=en"><img src="https://img.shields.io/badge/Google%20Scholar-4285F4?style=for-the-badge&logo=googlescholar&logoColor=white" alt="Google Scholar"></a>
  <a href="https://www.linkedin.com/in/yousef-mehana-908716151/"><img src="https://img.shields.io/badge/LinkedIn-0A66C2?style=for-the-badge" alt="LinkedIn"></a>
  <a href="mailto:youssefmohana7@gmail.com"><img src="https://img.shields.io/badge/Email-F47B3C?style=for-the-badge&logo=gmail&logoColor=white" alt="Email"></a>
</p>

<p align="center">
  <b><a href="#-featured-work">Featured work</a></b> ·
  <b><a href="#-publications">Publications</a></b> ·
  <b><a href="#-robotics-and-more">Robotics and more</a></b> ·
  <b><a href="#-toolbox">Toolbox</a></b> ·
  <b><a href="#-achievements">Achievements</a></b>
</p>

I'm a research engineer and tech mentor from Egypt 🇪🇬. I work on computer vision for health and robotics, and I build systems and developer tools in Rust.

- 🔭 Building an autism learning platform with FastAPI and PyTorch
- 🎓 M.Sc. in Computer Science at AASTMT, GPA 3.96 / 4.0
- 🤝 Mentored 30+ competition teams

## 🚀 Featured work

### [IronMind](https://github.com/youssefmohana/IronMind): an operating system for AI agents

<a href="https://github.com/youssefmohana/IronMind"><img src="https://raw.githubusercontent.com/youssefmohana/IronMind/HEAD/docs/assets/demo.gif" alt="A recording of IronMind: neofetch in the terminal, a chat, eight agents at work, and a small network learning" width="100%"></a>

**Let AI agents work on your PC, without handing them your PC.** IronMind boots into its own kernel, with no Linux or Windows underneath. The kernel, drivers, desktop, shell and language-model engine are about 49,000 lines of Rust, in one 5.4 MB file.

- 🧠 Up to 32 agents share one copy of a model
- 🛡️ Programs run cut off from the kernel, and their file changes wait for your yes
- 🖥️ 16 apps, 140 shell commands, and Arabic support

| On the same laptop | IronMind | Linux |
|---|---:|---:|
| 8 AI agents | **122 tokens/s** | 42 as 8 programs, 118 as one |
| Starting a cut-off program | **2.1 ms** | 6.2 ms with bubblewrap |
| Loading a model from disk | **0.33 s** | 0.97 s |
| One chat, alone | 38.8 tokens/s | **41.1 tokens/s** |

IronMind is young and tested only in virtual machines. [See every benchmark](https://github.com/youssefmohana/IronMind/blob/HEAD/docs/benchmarks.md)

### [Tellback](https://github.com/youssefmohana/Dev-Tellback): your AI wrote it, can you say what it does? 🆕

<a href="https://github.com/youssefmohana/Dev-Tellback"><img src="https://raw.githubusercontent.com/youssefmohana/Dev-Tellback/HEAD/docs/images/hero.svg" alt="Tellback: the agent said all tests pass, and Tellback found edits made after the last test run" width="100%"></a>

For the person who signs off on code an AI wrote. Tellback shows what changed in each function, who calls it, and what the agent never mentioned. It works from your code, git history and the agent's own log. There is no AI model inside, and the review stays on your computer.

Written in Rust. Works in VS Code, Cursor, Windsurf and VSCodium, and in other editors through a language server.

<details>
<summary><b>Watch a review</b></summary>
<br>
<img src="https://raw.githubusercontent.com/youssefmohana/Dev-Tellback/HEAD/docs/gifs/review.gif" alt="The Tellback Review page: changed functions, with facts, callers and the difference" width="100%">
</details>

### [PaperMorph](https://github.com/youssefmohana/PaperMorph): new shape, same words

<a href="https://github.com/youssefmohana/PaperMorph"><img src="https://raw.githubusercontent.com/youssefmohana/PaperMorph/HEAD/assets/banner.svg" alt="PaperMorph: new shape, same words" width="100%"></a>

A skill for Claude and Codex that moves a finished paper into a journal or conference template, between Word and LaTeX in both directions. Scripts compare every word with the original, so the text stays yours.

<a href="https://github.com/youssefmohana/PaperMorph"><img src="https://img.shields.io/github/stars/youssefmohana/PaperMorph?style=flat-square&color=6b5fc7" alt="PaperMorph stars"></a>

### [Enhancement MultiAgent](https://github.com/youssefmohana/EnhancmentMultiAgent): smarter data augmentation

Specialised agents choose and apply image augmentations, then quality gates check whether the results are worth training on. Vision LLM checks are in progress.

## 📚 Publications

| Year | Paper | Where |
|:---:|---|---|
| 2026 | **GazeXTextNet: Multimodal Deep Learning Framework for Improved Chest X-ray-Based Disease Diagnosis**<br>Youssef A. Mehanna, Radwa Fathalla, Mohamed Shaheen | Journal of Al-Azhar University Engineering Sector<br>[DOI](https://doi.org/10.21608/auej.2026.501974) |
| 2024 | **IMITASD: Imitation Assessment Model for Children with Autism Based on Human Pose Estimation**<br>Hany Said, Khaled Mahar, Shaymaa Sorour, Ahmed Elsheshai, Ramy Shaaban, Mohamed Hesham, Mustafa Khadr, Youssef Mehanna, Ammar Basha, Fahima Maghraby | Mathematics (MDPI), 12(21), 3438<br>[DOI](https://doi.org/10.3390/math12213438) |

**IMITASD in short:** a webcam and a mid-range computer score how a child imitates a lesson. Scoring takes under 3 seconds and correlates with therapists' scores at about 0.9, tested on 268 videos of 11 children.

## 🤖 Robotics and more

| Project | What it is |
|---|---|
| 🌊 [Autonomous Underwater Vehicle](https://github.com/youssefmohana/AUVS) | B.Sc. team project for underwater exploration: ROS, YOLO detection, image enhancement and VR. [Read the thesis](https://github.com/youssefmohana/AUVS/tree/HEAD/Thesis) |
| 🔗 Blockchain health platform | Patient data protected by smart contracts, with Ethereum, React and FastAPI |
| 👀 [Vision Course 2023](https://github.com/youssefmohana/VisionCourse2023) | Computer vision course notebooks, from OpenCV basics to CNNs |
| 🎤 [Voice cloning microservice](https://github.com/youssefmohana/Voice-Cloning-MircoService) | Voice cloning served through FastAPI |
| 📡 [IoT storage analysis](https://github.com/youssefmohana/JOIOTDB) | The same sensor app on MySQL, SQLite and TinyDB, for comparison |

## 🧰 Toolbox

<p align="center">
  <img src="https://skillicons.dev/icons?i=python,rust,pytorch,tensorflow,opencv,ros,fastapi,docker,react,linux&perline=10" alt="Python, Rust, PyTorch, TensorFlow, OpenCV, ROS, FastAPI, Docker, React, Linux">
</p>

## 🏆 Achievements

- 🥇 1st place, MATE ROV Egypt Regional, 2021
- 🥈 2nd place, MATE ROV International Competition, 2021
- 🎓 Ranked 2nd of 210 B.Sc. graduates
- 💻 Mentored 5 ICPC qualifiers
