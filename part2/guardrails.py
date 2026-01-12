import ast


class Guardrail:

    FORBIDDEN = ["random", "requests", "http", "time.sleep"]

    def static_scan(self, source_code: str):
        for token in self.FORBIDDEN:
            if token in source_code:
                raise ValueError(f"Forbidden pattern detected: {token}")

        tree = ast.parse(source_code)
        for node in ast.walk(tree):
            if isinstance(node, ast.If):
                raise ValueError("Conditional logic not allowed outside spec")

    def validate_input_schema(self, predictions):
        if not isinstance(predictions, list):
            raise ValueError("Input must be list")

    def validate_output_schema(self, outputs):
        if not isinstance(outputs, list):
            raise ValueError("Output must be list")
