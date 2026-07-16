def validate_inputs(name, subjects):

    if name.strip() == "":
        return False, "Please enter your name."

    if len(subjects) == 0:
        return False, "Please select at least one subject."

    return True, ""