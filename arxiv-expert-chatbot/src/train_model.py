import os
import torch
from datasets import load_dataset
from transformers import AutoTokenizer, AutoModelForCausalLM
from peft import LoraConfig
from trl import SFTConfig, SFTTrainer

MODEL_PATH = os.path.abspath("smollm_model")
DATA_FILE = "training_data/train.jsonl"
OUTPUT_DIR = "trained_model"

def train_model():
    print("Loading training dataset...")
    dataset = load_dataset(
        "json",
        data_files=DATA_FILE,
        split="train"
    )
    print(f"Total training examples: {len(dataset)}")
    training_size = min(500, len(dataset))
    dataset = dataset.select(range(training_size))
    print(f"Examples used for LoRA training: {len(dataset)}")
    print("Loading tokenizer...")
    tokenizer = AutoTokenizer.from_pretrained(MODEL_PATH)
    if tokenizer.pad_token is None:
        tokenizer.pad_token = tokenizer.eos_token
    print("Loading base model...")
    model = AutoModelForCausalLM.from_pretrained(
        MODEL_PATH,
        dtype=torch.float32
    )
    model.config.use_cache = False
    lora_config = LoraConfig(
        r=8,
        lora_alpha=16,
        lora_dropout=0.05,
        bias="none",
        task_type="CAUSAL_LM",
        target_modules=[
            "q_proj",
            "k_proj",
            "v_proj",
            "o_proj"
        ]
    )
    training_args = SFTConfig(
        output_dir=OUTPUT_DIR,
        use_cpu=True,
        per_device_train_batch_size=1,
        gradient_accumulation_steps=4,
        num_train_epochs=1,
        learning_rate=2e-4,
        max_length=512,
        logging_steps=10,
        save_strategy="epoch",
        save_total_limit=1,
        report_to="none",
        dataset_num_proc=1,
        packing=False,
    )
    print("Starting LoRA fine-tuning...")
    trainer = SFTTrainer(
        model=model,
        processing_class=tokenizer,
        train_dataset=dataset,
        peft_config=lora_config,
        args=training_args,
    )
    trainer.train()
    print("Training completed.")
    print("Saving trained LoRA adapter...")
    trainer.save_model(OUTPUT_DIR)
    tokenizer.save_pretrained(OUTPUT_DIR)
    print(f"Trained model saved to: {OUTPUT_DIR}")

if __name__ == "__main__":
    train_model()