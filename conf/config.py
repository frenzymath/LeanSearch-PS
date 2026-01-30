"""
This module provide configurations.
"""

# INDEX_PATH = "res/mathlib_v4.24.0_ps0_1228/faiss_index.bin"
# TOKENIZER_PATH = "/volume/math/llm/e5-mistral-7b-instruct"
# MODEL_PATH = "../relate_theorem/res/embedding"
# ANSWER_PATH = "res/mathlib_v4.24.0_ps0_1228/answers.json"
INDEX_PATH = "res/v4.24.0_1228_qwen3_8b/faiss_index.bin"
TOKENIZER_PATH = "/volume/math/llm/Qwen3-Embedding-8B"
MODEL_PATH = TOKENIZER_PATH
ANSWER_PATH = "res/v4.24.0_1228_qwen3_8b/answers.json"
EXPIRE_TIME = 5 * 60

TEST_QUERY = """G : Type u_1
      inst✝ : Group G
      a b c : G
      ⊢ (fun x => a * x * b = c) (a⁻¹ * c * b⁻¹) ∧ ∀ (y : G), (fun x => a * x * b = c) y → y = a⁻¹ * c * b⁻¹"""
