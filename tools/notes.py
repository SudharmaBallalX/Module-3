notes = []


def save_note(note):

    notes.append(note)

    return "Note saved successfully!"


def get_notes():

    if not notes:
        return "No saved notes."

    return notes