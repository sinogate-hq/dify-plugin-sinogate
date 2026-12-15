from dify_plugin import ModelProvider
from dify_plugin.entities.model import ModelType


class SinoGateProvider(ModelProvider):
    def validate_provider_credentials(self, credentials: dict) -> None:
        self.get_model_instance(ModelType.LLM).validate_credentials(
            "deepseek-v4-1-flash-261017", credentials
        )
