
import torch
from transformers import AutoTokenizer, AutoModelForCausalLM


def load_local_model(model_path):
    print("\n[NeuroFence] Loading local AI model...")

    tokenizer = AutoTokenizer.from_pretrained(
        model_path,
        local_files_only=True,
        trust_remote_code=False
    )

    model = AutoModelForCausalLM.from_pretrained(
        model_path,
        local_files_only=True,
        trust_remote_code=False,
        use_safetensors=True,
        torch_dtype="auto"
    )

    device = "cuda" if torch.cuda.is_available() else "cpu"
    model.to(device)
    model.eval()

    print(f"[+] Model loaded successfully on {device}")

    return model, tokenizer, device
