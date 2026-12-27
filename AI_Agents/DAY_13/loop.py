from state import (
    create_state,
    add_action,
    record_observation,
    next_step,
    can_continue,
    finish
)
from fastmcp.exceptions import ToolError


async def run_agent_loop(
    user_request,
    planner,
    execute_action,
    format_answer,
    tools,
    tool_registry
):
    state = create_state(user_request)
    while can_continue(state):
        
        action = planner(
            state,
            tools
        )

        print(
            "Planner Selected:",
            action
        )

        if action["tool"] == "FINISH":

            answer = format_answer(
                state
            )

            finish(
                state,
                answer
            )

            break

        try:
            observation = await execute_action(
                action,
                state,
                tool_registry
            )
        except ToolError as error:
            observation = f"Tool error: {error}"

        add_action(
            state,
            action
        )

        record_observation(
            state,
            action,
            observation
        )

        next_step(
            state
        )

    return state

