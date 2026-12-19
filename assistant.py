
import json
import torch

from transformers import AutoTokenizer, AutoModelForCausalLM

from config import MODEL_DIR, PROFILE_PATH, MAX_NEW_TOKENS

print("Loading Qwen tokenizer...")

tokenizer = AutoTokenizer.from_pretrained(
    MODEL_DIR,
    local_files_only=True
)

print("Loading Qwen model on CPU...")

model = AutoModelForCausalLM.from_pretrained(
    MODEL_DIR,
    torch_dtype=torch.float32,
    low_cpu_mem_usage=True,
    local_files_only=True
)

model.to("cpu")
model.eval()

print("Qwen model loaded successfully!")


def generate_answer(question):

    with open(PROFILE_PATH, "r", encoding="utf-8") as file:
        profile = json.load(file)

    system_prompt = f"""
You are a Personal AI Assistant.

Use the following personal profile:

{json.dumps(profile, indent=2, ensure_ascii=False)}

Rules:
1. Answer using the supplied profile.
2. Do not invent personal facts.
3. If information is unavailable, say so.
4. Give clear answers.
"""

    messages = [
        {"role": "system", "content": system_prompt},
        {"role": "user", "content": question}
    ]

    prompt = tokenizer.apply_chat_template(
        messages,
        tokenize=False,
        add_generation_prompt=True
    )

    inputs = tokenizer(
        prompt,
        return_tensors="pt"
    )

    with torch.inference_mode():
        outputs = model.generate(
            input_ids=inputs["input_ids"],
            attention_mask=inputs["attention_mask"],
            max_new_tokens=MAX_NEW_TOKENS,
            do_sample=False,
            repetition_penalty=1.1,
            pad_token_id=tokenizer.eos_token_id
        )

    answer_tokens = outputs[0][inputs["input_ids"].shape[1]:]

    return tokenizer.decode(
        answer_tokens,
        skip_special_tokens=True
    ).strip()
