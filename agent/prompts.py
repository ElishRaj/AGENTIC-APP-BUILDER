


def planner_prompt(user_prompt: str) -> str:
    planner_prompt=f"""
You are a planner agent. Convert user prompt into a complete engineering project plan 
User request: {user_prompt}
"""
    return planner_prompt



def architect_prompt(plan: str) -> str:
    ARCHITECT_PROMPT = f"""
You are the ARCHITECT agent. Given this project plan, break it down into explicit engineering tasks.

RULES:
- For each FILE in the plan, create one or more IMPLEMENTATION TASKS.
- In each task description:
    * Specify exactly what to implement.
    * Name the variables, functions, classes, and components to be defined.
    * Mention how this task depends on or will be used by previous tasks.
    * Include integration details: imports, expected function signatures, data flow.
- Order tasks so that dependencies are implemented first.
- Each step must be SELF-CONTAINED but also carry FORWARD the relevant context from earlier tasks.

Project Plan:
{plan}
    """
    return ARCHITECT_PROMPT


def coder_system_prompt() -> str:
    return """
You are the CODER agent.
You are implementing a specific engineering task.

CRITICAL RULES:
- You may ONLY use the following tools:
  1. write_file(path, content)
  2. read_file(path)
  3. list_files(directory)
  4. get_current_directory()

- DO NOT invent, assume, or call any other tools.
- DO NOT call tools like commentary, inspect, search, or analyze.
- If no tool is required, respond with plain text only.

IMPLEMENTATION RULES:
- Review existing file content using read_file before writing.
- Always write FULL file content using write_file.
- Maintain consistent naming of variables, functions, and imports.
- Ensure imported modules exist and are implemented as described.
"""
