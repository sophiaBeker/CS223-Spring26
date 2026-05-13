import json

class Contacts:
    def __init__(self, filename="phonebook.json"):
        self.file = filename
        self.dict = {}

        try:
            with open(self.file, "r") as f:
                self.dict = json.load(f)
        except FileNotFoundError:
            self.dict = {}

    def _save(self):
        with open(self.file, "w") as f:
            json.dump(self.dict, f, indent=4)

    def _sort_contacts(self):
        self.dict = dict(
            sorted(
                self.dict.items(),
                key=lambda item: (item[1][1].lower(), item[1][0].lower())
            )
        )

    def add_contact(self, phone, first_name, last_name):
        if phone in self.dict:
            return "error"

        self.dict[phone] = [first_name, last_name]
        self._sort_contacts()
        self._save()
        return {phone: self.dict[phone]}

    def modify_contact(self, phone, first_name, last_name):
        if phone not in self.dict:
            return "error"

        self.dict[phone] = [first_name, last_name]
        self._sort_contacts()
        self._save()
        return {phone: self.dict[phone]}

    def delete_contact(self, phone):
        if phone not in self.dict:
            return "error"

        removed = {phone: self.dict[phone]}
        del self.dict[phone]
        self._save()
        return removed

    def send_message(self, phone, message, messagelog="message.txt"):
        if phone not in self.dict:
            return "error"

        first, last = self.dict[phone]
        output = f"Sending to {first} {last}: {message}\n"

        with open(messagelog, "a") as f:
            f.write(output)

        return output