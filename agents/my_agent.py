def get_sensor_history(bay, hours):
    # return a dict with fake data:
    # bay, avg_temp_c, avg_humidity
    return {"bay" : bay, "hours" : hours, "avg_temp_c" : 27, "avg_humidity" : 28}

def get_irrigation_log(bay):
    # return a dict with the bay and a list of irrigation gaps
    return {"bay": bay, "irrigation_gaps" : ["2026-10-13", "2026-12-14"]}

TOOLS = {
    "get_sensor_history": get_sensor_history,
    # add the other one
    "get_irrigation_log" : get_irrigation_log
}

print(TOOLS["get_sensor_history"](bay="bay 1", hours=48))
print(TOOLS["get_irrigation_log"](bay="bay 2"))


def fake_llm(messages):
    seen = [m["name"] for m in messages if m["role"] == "tool"]

    if "get_sensor_history" not in seen:
        return {"tool_call": {"name": "get_sensor_history",
                              "args": {"bay": 3, "hours": 48}}}

    if "get_irrigation_log" not in seen:
        return {"tool_call" : {"name" : "get_irrigation_log",
                               "args" : {"bay" : 3}}}  # request the irrigation tool, same shape as above

    return {"final" : "This is My Final Task"}             # a final answer: {"final": "some text"}

print(fake_llm([]))
print(fake_llm([{"role": "tool", "name": "get_sensor_history", "content": {}}]))

