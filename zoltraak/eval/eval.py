import os

from pydantic import BaseModel

import zoltraak.llms.litellm_api as litellm
import zoltraak.settings


class SchemaStatements(BaseModel):
    statements: str


def _import_deepeval():
    from deepeval.metrics import AnswerRelevancyMetric
    from deepeval.models import DeepEvalBaseLLM
    from deepeval.test_case import LLMTestCase

    return AnswerRelevancyMetric, DeepEvalBaseLLM, LLMTestCase


def _resolve_gemini_api_key() -> str:
    raw_keys = zoltraak.settings.gemini_api_keys or ""
    first_key = raw_keys.split(",")[0].strip() if raw_keys else ""
    return first_key or os.getenv("GEMINI_API_KEY", "")


def _build_custom_llm_class():
    _, DeepEvalBaseLLM, _ = _import_deepeval()

    class CustomLitellmDeepEval(DeepEvalBaseLLM):
        def __init__(self):
            super().__init__()
            self.model_name = zoltraak.settings.model_name
            self.gemini_api_keys = zoltraak.settings.gemini_api_keys or ""
            self.gemini_api_key = _resolve_gemini_api_key()

        def load_model(self, *args, **kwargs):
            """dummy"""

        def generate(self, prompt: str, schema: type[BaseModel] = SchemaStatements) -> str:  # noqa: W0221
            resp = litellm.generate_response_raw(
                model=self.model_name,
                prompt=prompt,
                api_key=self.gemini_api_key,
                response_format=schema,
            )
            if schema and hasattr(schema, "model_validate_json") and callable(schema.model_validate_json):
                return schema.model_validate_json(resp)
            return resp

        async def a_generate(self, prompt: str, schema: type[BaseModel] = SchemaStatements) -> str:  # noqa: W0221
            return self.generate(prompt, schema)

        def get_model_name(self) -> str:  # noqa: W0221
            return self.model_name

    return CustomLitellmDeepEval


def get_score(src_content: str, dst_content: str, relation: str = "input vs output") -> float:
    AnswerRelevancyMetric, _, LLMTestCase = _import_deepeval()
    CustomLitellmDeepEval = _build_custom_llm_class()
    deep_eval = CustomLitellmDeepEval()
    eval_input = f"""Please judge src_contents vs dst_content(=output).
The relation of src_content and dst_content is "{relation}".

src_content:
{src_content}
"""
    test_case = LLMTestCase(input=eval_input, actual_output=dst_content)
    metric = AnswerRelevancyMetric(model=deep_eval)
    ret = metric.measure(test_case)
    print("ret=", ret)
    if ret is None:
        if metric.reason and "The score is" in metric.reason:
            score_str = metric.reason.split("The score is")[1].strip()
            score_str = score_str.split(" ")[0]
            score_str = "".join(filter(lambda c: c.isdigit() or c in ".-", score_str))
            return float(score_str)
        return -1.0
    return ret


if __name__ == "__main__":
    print("eval.py loaded successfully (deepeval is lazily imported).")
