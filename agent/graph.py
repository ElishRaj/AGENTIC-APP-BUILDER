
from dotenv import load_dotenv
from langchain_groq.chat_models import ChatGroq
from .prompts import *
from .states import *
from langgraph.graph import StateGraph,END
from langchain.agents import create_agent as create_react_agent
from .tools import write_file, read_file, get_current_directory, list_files

load_dotenv()


llm=ChatGroq(model="openai/gpt-oss-120b")


def planner_agent(state:dict)->dict:
    user_prompt=state["user_prompt"]
    resp=llm.with_structured_output(Plan).invoke(planner_prompt(user_prompt))
    return {"plan":resp}

def architect_agent(state:dict)->dict:
    plan:Plan=state["plan"]
    resp=llm.with_structured_output(TaskPlan).invoke(architect_prompt(plan=plan.model_dump_json()))
    if resp is None:
        raise ValueError("Architect agent returned None")
    
    resp.plan=plan
    return {"task_plan":resp}

def coder_agent(state:dict)->dict:
    coder_state=state.get("coder_state")
    if coder_state is None:
        coder_state=CoderState(task_plan=state['task_plan'],current_step_idx=0)


    steps=coder_state.task_plan.implementation_steps
    if coder_state.current_step_idx>=len(steps):
        return {"coder_state":coder_state,"status":"DONE"}
    
    current_task=steps[coder_state.current_step_idx]
    existing_content=read_file.run(current_task.filepath)

    # user_prompt=(
    #     f"Task : {current_task.task_description}, File : {current_task.filepath}, Existing Content : {existing_content}, Use write_file(path,content) to save your changes."
    #     )
    user_prompt = (
        f"Task : {current_task.task_description}\n"
        f"File : {current_task.filepath}\n"
        f"Existing Content : {existing_content}\n"
        "Use write_file(path, content) to save your changes."
    )


    system_prompt=coder_system_prompt()

    coder_tools=[write_file,read_file,list_files,get_current_directory]
    react_agent=create_react_agent(llm,coder_tools)

    
    react_agent.invoke({"messages": [
        {"role": "system", "content": system_prompt},
        {"role": "user", "content": user_prompt}
        ]})

    coder_state.current_step_idx+=1

    return {"coder_state":coder_state}


graph=StateGraph(dict)

graph.add_node("planner",planner_agent)
graph.add_node("architect",architect_agent)
graph.add_node("coder",coder_agent)

graph.add_edge("planner","architect")
graph.add_edge("architect","coder")

graph.add_conditional_edges(
    "coder",
    lambda s:"END" if s.get("status")=="DONE" else "coder",
    {"END":END, "coder":"coder"}
)

graph.set_entry_point("planner")

agent=graph.compile()

if __name__=="__main__":

    user_prompt="create a simple calculator web application"

    result=agent.invoke({"user_prompt":user_prompt},{"recursion_limit":100})

    print(result)



