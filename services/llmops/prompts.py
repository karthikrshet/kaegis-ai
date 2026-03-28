from pydantic import BaseModel


class PromptTemplateRecord(BaseModel):
    prompt_id: str
    name: str
    version: int
    template: str
    variables: list[str]
    is_published: bool = True
    author: str = "AI Engineer"


class PromptRegistryService:
    def __init__(self):
        self.registry: dict[str, list[PromptTemplateRecord]] = {}

    def register_prompt(self, name: str, template: str, variables: list[str], author: str = "AI Engineer") -> PromptTemplateRecord:
        versions = self.registry.get(name, [])
        new_version = len(versions) + 1
        record = PromptTemplateRecord(
            prompt_id=f"p_{name}_v{new_version}",
            name=name,
            version=new_version,
            template=template,
            variables=variables,
            is_published=True,
            author=author,
        )
        if name not in self.registry:
            self.registry[name] = []
        self.registry[name].append(record)
        return record

    def get_latest(self, name: str) -> PromptTemplateRecord | None:
        versions = self.registry.get(name)
        if not versions:
            return PromptTemplateRecord(
                prompt_id=f"p_{name}_v1",
                name=name,
                version=1,
                template="You are an enterprise AI assistant for Aegis platform. Answer: {user_input}",
                variables=["user_input"],
                is_published=True,
            )
        return versions[-1]


prompt_registry = PromptRegistryService()
