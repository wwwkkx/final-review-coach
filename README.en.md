# final-review-coach

[中文](README.md)

Free revision material for five master's courses in information systems, plus a small web app that revises with you. Lessons are in Chinese; questions are in English with Chinese translations.

**[Open the web app](https://wwwkkx.github.io/final-review-coach/)**

Two ways to use it:

1. **Follow the fixed plan.** Lessons, exercises, model answers with marking points, recall cards and timed mock exams are laid out day by day. No network and no AI needed.
2. **Bring your own model.** Add your own API key and the coach teaches, marks, plans your day and writes new questions from your weak topics, following the rules in [`coach/`](coach/).

> An unofficial student project, not connected to any university or teacher. It contains no exam papers, slides, recordings or textbook text. All companies, cases and data are made up.

| Course | Lessons | Exercises | Mock exams |
|---|---|---|---|
| [Python programming and data analysis](courses/is5312-python/README.md) | 13 | 43 | 2 |
| [Systems analysis and design (UML)](courses/is5411-uml/README.md) | 9 | 53 | 2 |
| [Database management systems](courses/is5413-database/README.md) | 14 | 80 | 2 |
| [Generative AI for business](courses/is5542-genai/README.md) | 14 | 83 | 2 |
| [Management support and business intelligence](courses/is5740-bi/README.md) | 12 | 56 | 2 |

## Start

- **Read only:** open any course above on GitHub.
- **Online:** open the [web app](https://wwwkkx.github.io/final-review-coach/). No sign-up and no download.
- **Offline:** download the ZIP, unzip it and open `index.html`.
- **With your own model:** open Settings (设置), choose a service, paste your key, pick a model. Which version you need depends on the service:

| Service | Online page | Downloaded version (opened with `start`) |
|---|---|---|
| Anthropic, Google Gemini | Connects directly | Yes |
| OpenAI, DeepSeek, OpenRouter | Not tested, worth a try | Yes |
| Moonshot, Zhipu, Alibaba Model Studio, Volcengine Ark, SiliconFlow, Ollama | May be refused, use the download | Yes |

For the downloaded version you need Python 3 and nothing else. Run `start.bat` (Windows) or `./start.sh` (macOS, Linux). "Connects directly" means the provider's server said yes to a browser's preflight request. The helper was tested against mock services. No full conversation with a real key has been tested yet.

The app talks to OpenAI-compatible endpoints (`/chat/completions`) and to the Anthropic API (`/v1/messages`). Many providers block calls made straight from a web page, so `serve.py` forwards them from your own computer. It listens on 127.0.0.1 only and stores and logs nothing. Your key stays in your browser.

## Licence

Code: [MIT](LICENSE). Lessons, questions and figures: [CC BY 4.0](LICENSE-CONTENT). See [NOTICE.md](NOTICE.md) for sources and third-party components.
