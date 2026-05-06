START_SYMBOL = "S"

GRAMMAR = {

    "S": [
        ["GreetingResponse"],
        ["InfoResponse"],
        ["ActionResponse"],
        ["ClosingResponse"]
    ],

    # ---------- GREETING ----------
    "GreetingResponse": [
        ["Hello! How can I help you today?"],
        ["Hi! What would you like to know?"],
        ["Good morning! How may I assist you?"],
        ["Hey! Need help with something?"]
    ],

    # ---------- INFO ----------
    "InfoResponse": [
        ["I can provide information about", "Topic"],
        ["Here is information about", "Topic"],
        ["You can ask me about", "Topic"],
        ["I can help you with", "Topic"]
    ],

    # ---------- ACTION ----------
    "ActionResponse": [
        ["I can help you view", "Topic"],
        ["Opening", "Topic"],
        ["Checking", "Topic"],
        ["Accessing", "Topic"]
    ],

    # ---------- CLOSING ----------
    "ClosingResponse": [
        ["Goodbye!"],
        ["Have a great day!"],
        ["See you soon!"]
    ],

    # ---------- TOPICS ----------
    "Topic": [
        ["Courses"],
        ["Attendance"],
        ["Exam Results"],
        ["Assignments"],
        ["Timetable"],
        ["Events"]
    ]
}