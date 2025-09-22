from promptify import Prompter, Pipeline


class PromptifyBuilder:
    def __init__(self, model):
        self.model = model
        self.context = ""
        self.parameters = {}
        self.template = ""

    def setContext(self, context: str):
        self.context = context
        return self

    def addParameter(self, paramKey, paramValue):
        self.parameters[paramKey] = paramValue
        return self

    def setTemplate(self, template: str):
        self.template = template
        self.prompter = Prompter(template)
        self.pipeline = Pipeline(self.prompter, self.model)
        return self

    def build(self):
        print(self.parameters)
        result = self.pipeline.fit(text_input=self.context, **self.parameters)
        print("RESULT", result)
        return result
