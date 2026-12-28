import json
import sys
from urllib.request import Request, urlopen
from urllib.error import HTTPError


MODEL = "qwen2.5:1.5b"
URL = "http://127.0.0.1:11434/api/chat"


def ask(role, prompt, history=(), schema=None, temperature=0.3):
    messages = [{"role": "system", "content": role}]
    messages.extend(history)
    messages.append({"role": "user", "content": prompt})

    data = {
        "model": MODEL,
        "stream": True,
        "messages": messages,
        "options": {
            "num_ctx": 4096,
            "num_predict": 1024,
            "repeat_penalty": 1.2,
            "temperature": 0 if schema else temperature
        }
    }

    if schema:
        data["format"] = schema

    req = Request(
        URL,
        data=json.dumps(data).encode("utf-8"),
        headers={"Content-Type": "application/json"}
    )

    print("Thinking...\n", flush=True)

    full_answer = []

    try:
        with urlopen(req, timeout=180) as response:
            while True:
                line = response.readline()
                if not line:
                    break
                chunk = json.loads(line.decode("utf-8"))
                text = chunk.get("message", {}).get("content", "")
                if text:
                    sys.stdout.write(text)
                    sys.stdout.flush()
                    full_answer.append(text)
                if chunk.get("done"):
                    if chunk.get("done_reason") == "length":
                        eval_count = chunk.get("eval_count", 0)
                        print(f"\n\n[Token limit khatm ho gayi! ({eval_count} tokens generate hue)]")
                    break

        print()
        return "".join(full_answer).strip()

    except HTTPError as err:
        print("Ollama error", err.code, "- check ollama list and RAM.")

    except OSError:
        print("Open Ollama or retry with a smaller model.")

    except (ValueError, KeyError, TypeError, AttributeError):
        print("Incomplete reply. Try a shorter request.")

    return ""


if __name__ == "__main__":
    ask("Be brief.", "Say hello to the class.")