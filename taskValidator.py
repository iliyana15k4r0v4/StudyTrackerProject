"""For parts 5–6, create a small class such as TaskValidator containing the validation rules. Define and document its
public method, inputs and result, then use that class from your Flask form-processing code. Keep its rule logic
separate from Flask requests and database connections so its unit tests can run without a server or database.
Elaborate object-oriented architecture or design patterns are not require"""


class TaskValidator:
    def validate(self, title, subject, description=""):

        title = (title or "").strip()
        subject = (subject or "").strip()
        desc = (description or "").strip()

        if title == "":
            return False, "Title is required."
        elif len(title) > 50:
            return False, f"Title must be 50 characters or fewer."
        elif subject == "":
            return False, "Subject is required."

        return True, {
            "title": title,
            "subject": subject,
            "description": desc
        }