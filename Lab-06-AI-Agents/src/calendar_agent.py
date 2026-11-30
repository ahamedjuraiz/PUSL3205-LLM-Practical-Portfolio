"""Part D: desktop OAuth Calendar agent with explicit approval for event creation."""
import argparse
import json
import os
from datetime import datetime, time, timedelta
from pathlib import Path
from zoneinfo import ZoneInfo

from google.auth.transport.requests import Request
from google.oauth2.credentials import Credentials
from google_auth_oauthlib.flow import InstalledAppFlow
from googleapiclient.discovery import build
from langchain_core.messages import HumanMessage, SystemMessage
from langchain_core.tools import tool
from langchain_ollama import ChatOllama

ROOT = Path(__file__).resolve().parents[1]
SCOPES = ["https://www.googleapis.com/auth/calendar.events"]
ZONE = ZoneInfo("Asia/Colombo")
MODEL = "llama3.2:3b"

def service():
    credentials_file = ROOT / "credentials.json"
    token_file = ROOT / "token.json"
    creds = None
    if token_file.is_file():
        creds = Credentials.from_authorized_user_file(str(token_file), SCOPES)
    if not creds or not creds.valid:
        if creds and creds.expired and creds.refresh_token:
            creds.refresh(Request())
        else:
            if not credentials_file.is_file():
                raise FileNotFoundError("Save the desktop OAuth JSON as credentials.json in Lab 06.")
            flow = InstalledAppFlow.from_client_secrets_file(str(credentials_file), SCOPES)
            creds = flow.run_local_server(port=0)
        token_file.write_text(creds.to_json(), encoding="utf-8")
    return build("calendar", "v3", credentials=creds, cache_discovery=False)

def parse_local(value):
    return datetime.strptime(value, "%Y-%m-%dT%H:%M").replace(tzinfo=ZONE)

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest="operation", required=True)
    sub.add_parser("today", help="Read today's calendar events")
    create = sub.add_parser("create", help="Propose one test event for explicit confirmation")
    create.add_argument("--title", required=True)
    create.add_argument("--start", required=True, help="YYYY-MM-DDTHH:MM in Asia/Colombo")
    create.add_argument("--end", required=True, help="YYYY-MM-DDTHH:MM in Asia/Colombo")
    args = parser.parse_args()
    calendar_id = os.environ.get("LAB06_CALENDAR_ID", "primary")
    if args.operation == "create":
        try:
            start, end = parse_local(args.start), parse_local(args.end)
        except ValueError:
            parser.error("Use YYYY-MM-DDTHH:MM for start and end.")
        if not args.title.strip() or len(args.title) > 120 or end <= start or start <= datetime.now(ZONE):
            parser.error("Provide a nonempty title, future start, and end after start.")
    print("Calendar:", "primary" if calendar_id == "primary" else "configured test calendar")
    print("Timezone:", ZONE.key)

    @tool
    def today_schedule() -> str:
        """Read today's scheduled events from the selected calendar."""
        day = datetime.now(ZONE).date()
        lower = datetime.combine(day, time.min, tzinfo=ZONE)
        upper = datetime.combine(day + timedelta(days=1), time.min, tzinfo=ZONE)
        api = service()
        events = []
        page_token = None
        while True:
            data = api.events().list(calendarId=calendar_id, timeMin=lower.isoformat(),
                timeMax=upper.isoformat(), singleEvents=True, orderBy="startTime",
                pageToken=page_token).execute()
            for event in data.get("items", []):
                events.append({"summary": event.get("summary", "(untitled)"),
                    "start": event["start"].get("dateTime", event["start"].get("date")),
                    "end": event["end"].get("dateTime", event["end"].get("date"))})
            page_token = data.get("nextPageToken")
            if not page_token:
                break
        return json.dumps({"status":"ok", "date":str(day), "count":len(events),
                           "events":events}, ensure_ascii=False)

    @tool
    def create_event(title: str, start: str, end: str) -> str:
        """Create exactly the specified calendar event after user approval. Times are YYYY-MM-DDTHH:MM in Asia/Colombo."""
        if args.operation != "create" or (title, start, end) != (args.title, args.start, args.end):
            raise ValueError("Event arguments differ from explicit user request.")
        begin, finish = parse_local(start), parse_local(end)
        if begin <= datetime.now(ZONE) or finish <= begin:
            raise ValueError("Event times are no longer valid.")
        print("Event preview:", json.dumps({"title":title,"start":begin.isoformat(),
                                          "end":finish.isoformat(),"calendar":"primary" if calendar_id=="primary" else "test calendar"}, ensure_ascii=False))
        if input("Create this real Google Calendar event? Type YES to approve: ").strip() != "YES":
            return json.dumps({"status":"cancelled","created":False})
        api = service()
        body = {"summary":title,"start":{"dateTime":begin.isoformat(),"timeZone":ZONE.key},
                "end":{"dateTime":finish.isoformat(),"timeZone":ZONE.key}}
        result = api.events().insert(calendarId=calendar_id, body=body, sendUpdates="none").execute()
        return json.dumps({"status":"ok","created":True,"event_id":result["id"],
                           "summary":result.get("summary"),"start":result.get("start"),
                           "end":result.get("end")},ensure_ascii=False)

    chosen = today_schedule if args.operation == "today" else create_event
    if args.operation == "today":
        expected = {}
        prompt = "What is today's schedule? Call today_schedule once with no arguments."
    else:
        expected = {"title":args.title,"start":args.start,"end":args.end}
        prompt = "Call create_event exactly once with these exact arguments: " + json.dumps(expected)
    llm = ChatOllama(model=MODEL, temperature=0, num_gpu=0, num_ctx=4096,
                     num_predict=256).bind_tools([chosen])
    response = llm.invoke([SystemMessage(content="You are a calendar agent. Select only the available tool and copy exact user arguments. Do not invent event details."),
                           HumanMessage(content=prompt)])
    calls = response.tool_calls
    if len(calls) == 1 and calls[0]["name"] == chosen.name and calls[0]["args"] == expected:
        print("Tool selection: model")
        print("Tool call:", json.dumps(calls[0], ensure_ascii=False))
    elif args.operation == "today":
        print("Tool selection: deterministic read-only fallback")
        print("Rejected model tool calls:", json.dumps(calls, ensure_ascii=False))
    else:
        print("Rejected model tool calls:", json.dumps(calls, ensure_ascii=False))
        print("No valid event tool call. No event created.")
        return
    try:
        result = json.loads(chosen.invoke(expected))
    except Exception as exc:
        print("Calendar operation failed:", type(exc).__name__, str(exc))
        print("Do not retry a failed creation blindly; check Calendar first.")
        return
    print("Tool result:", json.dumps(result, ensure_ascii=False, indent=2))
    if args.operation == "today":
        print("Agent: Today's schedule retrieved; event count:", result["count"])
    elif result.get("created"):
        print("Agent: Event created successfully.")
    else:
        print("Agent: Event creation cancelled.")

if __name__ == "__main__":
    main()
