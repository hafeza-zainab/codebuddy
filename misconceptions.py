"""Fixed beginner-debugging misconception labels used by CodeBuddy."""

from __future__ import annotations

from collections.abc import Mapping


MISCONCEPTIONS: dict[str, dict[str, str]] = {
    "off_by_one": {
        "name": "Off-by-one counting",
        "explanation": "Beginners often mix up whether a range includes its starting or ending value.",
    },
    "assignment_vs_equality": {
        "name": "Assignment versus comparison",
        "explanation": "Beginners can confuse storing a value with checking whether two values are equal.",
    },
    "scope_confusion": {
        "name": "Scope confusion",
        "explanation": "A name created inside one part of a program may not be available in another part.",
    },
    "mutable_default": {
        "name": "Mutable default argument",
        "explanation": "A default list or dictionary can be shared between calls instead of being recreated.",
    },
    "string_number": {
        "name": "String versus number confusion",
        "explanation": "Text that looks numeric is still different from a number when a program combines values.",
    },
    "missing_return": {
        "name": "Missing return value",
        "explanation": "A function that calculates something must return it if later code needs that result.",
    },
    "block_structure": {
        "name": "Block structure and indentation",
        "explanation": "Indentation tells Python which statements belong together under a condition or loop.",
    },
    "none_handling": {
        "name": "None handling",
        "explanation": "Some operations produce no value, and that result cannot always be used like regular data.",
    },
    "loop_never_ends": {
        "name": "Loop does not make progress",
        "explanation": "A loop can continue forever if the condition never changes toward becoming false.",
    },
    "wrong_variable": {
        "name": "Wrong or undefined variable",
        "explanation": "A small spelling difference or a missing definition can make a name unavailable.",
    },
    "forgot_call": {
        "name": "Function not called",
        "explanation": "Writing a function's name does not run it unless the program calls the function.",
    },
    "copies_references": {
        "name": "Copies versus shared references",
        "explanation": "Two variables can point to the same list or object, so changing one can affect both.",
    },
    "missing_key": {
        "name": "Missing dictionary key",
        "explanation": "A dictionary lookup fails when the requested key was never added to that dictionary.",
    },
}

NOT_SURE = {
    "name": "Not sure",
    "explanation": "This error does not clearly point to one common beginner misconception.",
}

ERROR_TYPE_FALLBACKS = {
    "IndexError": "off_by_one",
    "KeyError": "missing_key",
    "NameError": "wrong_variable",
    "UnboundLocalError": "scope_confusion",
    "IndentationError": "block_structure",
    "TabError": "block_structure",
    "TypeError": "string_number",
}


def misconception_for_id(misconception_id: object) -> Mapping[str, str] | None:
    """Return a taxonomy entry only when the supplied ID is valid."""
    if not isinstance(misconception_id, str):
        return None
    return MISCONCEPTIONS.get(misconception_id)


def fallback_misconception(error_type: object) -> tuple[str | None, Mapping[str, str]]:
    """Map a recognized error type to a label, otherwise return Not sure."""
    misconception_id = ERROR_TYPE_FALLBACKS.get(str(error_type))
    if misconception_id is None:
        return None, NOT_SURE
    return misconception_id, MISCONCEPTIONS[misconception_id]
