import os
import json
from datetime import datetime, date


class TaskManager:
    """Handles the data logic for the Task Checklist"""

    def __init__(self, data_file="tasks_checklist.json"):
        self.data_file = data_file
        self.tasks = self._load_tasks()

    def _load_tasks(self):
        if os.path.exists(self.data_file):
            try:
                with open(self.data_file, "r", encoding='utf-8') as f:
                    return json.load(f)
            except Exception:
                return []
        return []

    def _save_tasks(self):
        try:
            with open(self.data_file, "w", encoding='utf-8') as f:
                json.dump(self.tasks, f, indent=2, ensure_ascii=False)
            return True
        except Exception:
            return False

    def add_task(self, content):
        self.tasks.append({"content": content, "done": False, "time": ""})
        return self._save_tasks()

    def update_deadline(self, index, deadline_str):
        if 0 <= index < len(self.tasks):
            self.tasks[index]["time"] = deadline_str
            return self._save_tasks()
        return False

    def toggle_done(self, index, status):
        if 0 <= index < len(self.tasks):
            self.tasks[index]["done"] = status
            return self._save_tasks()
        return False

    def delete_task(self, index):
        if 0 <= index < len(self.tasks):
            del self.tasks[index]
            return self._save_tasks()
        return False

    def reset_data(self):
        self.tasks = []
        return self._save_tasks()


class SimpleBudgetTracker:
    def __init__(self, data_file="budget_data.json"):
        self.data_file = data_file
        self.budget_items = self._load_data()

    def _load_data(self):
        try:
            if os.path.exists(self.data_file):
                with open(self.data_file, 'r', encoding='utf-8') as f:
                    return json.load(f)
        except Exception:
            pass
        return []

    def _save_data(self):
        try:
            with open(self.data_file, 'w', encoding='utf-8') as f:
                json.dump(self.budget_items, f, ensure_ascii=False, indent=2)
            return True
        except Exception:
            return False

    def add_budget_item(self, category, planned_amount, notes=""):
        new_id = max([item.get('id', 0) for item in self.budget_items], default=0) + 1
        new_item = {
            'id': new_id,
            'category': category,
            'planned_amount': float(planned_amount),
            'actual_amount': 0.0,
            'notes': notes
        }
        self.budget_items.append(new_item)
        return self._save_data()

    def update_actual_spending(self, item_id, actual_amount):
        for item in self.budget_items:
            if item['id'] == item_id:
                item['actual_amount'] = float(actual_amount)
                return self._save_data()
        return False

    def delete_budget_item(self, item_id):
        self.budget_items = [item for item in self.budget_items if item['id'] != item_id]
        return self._save_data()

    def get_budget_summary(self):
        if not self.budget_items:
            return {'has_data': False}
        total_planned = sum(item['planned_amount'] for item in self.budget_items)
        total_actual = sum(item['actual_amount'] for item in self.budget_items)
        return {
            'has_data': True,
            'total_planned': total_planned,
            'total_actual': total_actual,
            'total_difference': total_actual - total_planned,
            'items': self.budget_items,
            'is_over_budget': (total_actual - total_planned) > 0
        }

    def reset_data(self):
        self.budget_items = []
        return self._save_data()


class CountdownTimer:
    def __init__(self, data_file="countdown_data.json"):
        self.data_file = data_file
        self.event_data = self._load_data()

    def _load_data(self):
        try:
            if os.path.exists(self.data_file):
                with open(self.data_file, 'r', encoding='utf-8') as f:
                    data = json.load(f)
                    if 'event_date' in data and data['event_date']:
                        data['event_date'] = datetime.strptime(data['event_date'], "%Y-%m-%d").date()
                    return data
        except Exception:
            pass
        return {'event_name': '', 'event_date': None}

    def _save_data(self):
        try:
            save_data = self.event_data.copy()
            if save_data['event_date']:
                save_data['event_date'] = save_data['event_date'].isoformat()
            with open(self.data_file, 'w', encoding='utf-8') as f:
                json.dump(save_data, f, ensure_ascii=False, indent=2)
            return True
        except Exception:
            return False

    def set_event(self, event_name, event_date):
        today = date.today()
        if event_date < today:
            return False, "Date must be in the future"
        self.event_data['event_name'] = event_name
        self.event_data['event_date'] = event_date
        if self._save_data():
            return True, "Event set successfully!"
        else:
            return False, "Failed to save event"

    def get_countdown_info(self):
        if not self.event_data.get('event_date'):
            return {'has_event': False}
        today = date.today()
        event_date = self.event_data['event_date']
        days_remaining = (event_date - today).days
        return {
            'has_event': True,
            'event_name': self.event_data.get('event_name', 'My Event'),
            'event_date': event_date,
            'days_remaining': max(0, days_remaining)
        }

    def clear_event(self):
        self.event_data = {'event_name': '', 'event_date': None}
        return self._save_data()

    def reset_data(self):
        return self.clear_event()


class GuestListManager:
    """Handles Saving and Loading the Guest List"""

    def __init__(self, data_file="guest_list.json"):
        self.data_file = data_file
        self.guests = self._load_data()

    def _load_data(self):
        if os.path.exists(self.data_file):
            try:
                with open(self.data_file, "r", encoding='utf-8') as f:
                    return json.load(f)
            except Exception:
                return []
        return []

    def _save_data(self):
        try:
            with open(self.data_file, "w", encoding='utf-8') as f:
                json.dump(self.guests, f, indent=2, ensure_ascii=False)
            return True
        except Exception:
            return False

    def add_guest(self, name, rsvp):
        # Check for duplicates (case-insensitive)
        if any(g['name'].lower() == name.lower() for g in self.guests):
            return False, "Guest already exists!"

        self.guests.append({"name": name, "rsvp": rsvp})
        if self._save_data():
            return True, "Guest added successfully"
        return False, "Failed to save guest"

    def delete_guest(self, name):
        initial_count = len(self.guests)
        self.guests = [g for g in self.guests if g['name'] != name]

        if len(self.guests) < initial_count:
            self._save_data()
            return True
        return False

    def reset_data(self):
        self.guests = []
        return self._save_data()