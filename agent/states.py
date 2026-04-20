
from pydantic import BaseModel, Field, ConfigDict
from typing import Optional

class File(BaseModel):
    path:str=Field("The path of file to be created or modified.")
    purpose:str=Field("The purpose of the file, e.g. 'main application logic ', 'data processing module', etc. ")

class Plan(BaseModel):
    name:str=Field("The name of the project.")
    description:str=Field("A brief description of the project. oneline description of the app to be built.")
    techstack:str=Field("The tech stack to be used in the project, e.g. 'React', 'python' , 'flask', 'jsvsacript' , 'css' .")
    features:list[str]=Field("A list of features to be implemented in the project. e.g. 'user authentication', 'data visualization', etc.")
    files:list[File]=Field("A list of files to be created or modified in the project along with their purpose.")


class ImplementationTask(BaseModel):
    filepath: str = Field(description="The path to the file to be modified")
    task_description: str = Field(description="A detailed description of the task to be performed on the file, e.g. 'add user authentication', 'implement data processing logic', etc.")


class TaskPlan(BaseModel):
    implementation_steps: list[ImplementationTask] = Field(description="A list of steps to be taken to implement the task")
    model_config = ConfigDict(extra="allow")

class CoderState(BaseModel):
    task_plan: TaskPlan = Field(description="The plan for the task to be implemented")
    current_step_idx: int = Field(0, description="The index of the current step in the implementation steps")
    current_file_content: Optional[str] = Field(None, description="The content of the file currently being edited or created")