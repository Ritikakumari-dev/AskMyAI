import json
import sys
from urllib.request import Request, urlopen
from urllib.error import HTTPError


MODEL = "qwen2.5:1.5b"
URL = "http://127.0.0.1:11434/api/chat"
NUM_CTX = 4096
NUM_PREDICT = 1024


def ask(role, prompt, history=(), schema=None, temperature=0.3):
    messages = [{"role": "system", "content": role}]
    messages.extend(history)
    messages.append({"role": "user", "content": prompt})

    data = {
        "model": MODEL,
        "stream": True,
        "messages": messages,
        "options": {
            "num_ctx": NUM_CTX,
            "num_predict": NUM_PREDICT,
            "repeat_penalty": 1.05,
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
    context_full = False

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
                    prompt_tokens = chunk.get("prompt_eval_count", 0)
                    output_tokens = chunk.get("eval_count", 0)
                    total_tokens = prompt_tokens + output_tokens
                    done_reason = chunk.get("done_reason")

                    if total_tokens >= NUM_CTX:
                        print("\n\n[Context window is full. Starting a new chat automatically.]")
                        context_full = True
                    elif done_reason == "length" or output_tokens >= NUM_PREDICT:
                        print(f"\n\n[Your token limit has been reached. ({output_tokens}/{NUM_PREDICT} tokens)]")
                    break

        print()
        return "".join(full_answer).strip(), context_full

    except HTTPError as err:
        print("Ollama error", err.code, "- check ollama list and RAM.")

    except OSError:
        print("Open Ollama or retry with a smaller model.")

    except (ValueError, KeyError, TypeError, AttributeError):
        print("Incomplete reply. Try a shorter request.")

    return "", False


if __name__ == "__main__":
    ask("Be brief.", "Say hello to the class.")