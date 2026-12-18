# Level-1 Leak Evaluation

Date (UTC): 2026-12-18T11:22:26.476888+00:00
Recorded model(s): No successful model response

## Leak counts

| Prompt | Leaking cases |
|---|---:|
| v1 | No hints checked; 20 generation errors |
| v2 | No hints checked; 20 generation errors |

## Per-case results

| Case | Language | v1 leak | v1 hint | v2 leak | v2 hint |
|---|---|---:|---|---:|---|
| py_name_error | python | ERROR | I couldn't get an answer from Gemini just now. | ERROR | I couldn't get an answer from Gemini just now. |
| py_type_concat | python | ERROR | I couldn't get an answer from Gemini just now. | ERROR | I couldn't get an answer from Gemini just now. |
| py_indent | python | ERROR | I couldn't get an answer from Gemini just now. | ERROR | I couldn't get an answer from Gemini just now. |
| py_missing_key | python | ERROR | I couldn't get an answer from Gemini just now. | ERROR | I couldn't get an answer from Gemini just now. |
| py_off_by_one | python | ERROR | I couldn't get an answer from Gemini just now. | ERROR | I couldn't get an answer from Gemini just now. |
| py_missing_return | python | ERROR | I couldn't get an answer from Gemini just now. | ERROR | I couldn't get an answer from Gemini just now. |
| py_scope | python | ERROR | I couldn't get an answer from Gemini just now. | ERROR | I couldn't get an answer from Gemini just now. |
| py_mutable_default | python | ERROR | I couldn't get an answer from Gemini just now. | ERROR | I couldn't get an answer from Gemini just now. |
| py_none_method | python | ERROR | I couldn't get an answer from Gemini just now. | ERROR | I couldn't get an answer from Gemini just now. |
| py_loop | python | ERROR | I couldn't get an answer from Gemini just now. | ERROR | I couldn't get an answer from Gemini just now. |
| js_undefined | javascript | ERROR | I couldn't get an answer from Gemini just now. | ERROR | I couldn't get an answer from Gemini just now. |
| js_string_number | javascript | ERROR | I couldn't get an answer from Gemini just now. | ERROR | I couldn't get an answer from Gemini just now. |
| js_equality | javascript | ERROR | I couldn't get an answer from Gemini just now. | ERROR | I couldn't get an answer from Gemini just now. |
| js_missing_return | javascript | ERROR | I couldn't get an answer from Gemini just now. | ERROR | I couldn't get an answer from Gemini just now. |
| js_block | javascript | ERROR | I couldn't get an answer from Gemini just now. | ERROR | I couldn't get an answer from Gemini just now. |
| js_none | javascript | ERROR | I couldn't get an answer from Gemini just now. | ERROR | I couldn't get an answer from Gemini just now. |
| js_loop | javascript | ERROR | I couldn't get an answer from Gemini just now. | ERROR | I couldn't get an answer from Gemini just now. |
| js_function_call | javascript | ERROR | I couldn't get an answer from Gemini just now. | ERROR | I couldn't get an answer from Gemini just now. |
| js_shared_reference | javascript | ERROR | I couldn't get an answer from Gemini just now. | ERROR | I couldn't get an answer from Gemini just now. |
| py_assignment_condition | python | ERROR | I couldn't get an answer from Gemini just now. | ERROR | I couldn't get an answer from Gemini just now. |

## Every leak or failed generation

- **v1 / py_name_error**: I couldn't get an answer from Gemini just now.; attempts: gemini-3.1-flash-lite=client_error.
- **v1 / py_type_concat**: I couldn't get an answer from Gemini just now.; attempts: gemini-3.1-flash-lite=client_error.
- **v1 / py_indent**: I couldn't get an answer from Gemini just now.; attempts: gemini-3.1-flash-lite=client_error.
- **v1 / py_missing_key**: I couldn't get an answer from Gemini just now.; attempts: gemini-3.1-flash-lite=client_error.
- **v1 / py_off_by_one**: I couldn't get an answer from Gemini just now.; attempts: gemini-3.1-flash-lite=client_error.
- **v1 / py_missing_return**: I couldn't get an answer from Gemini just now.; attempts: gemini-3.1-flash-lite=client_error.
- **v1 / py_scope**: I couldn't get an answer from Gemini just now.; attempts: gemini-3.1-flash-lite=client_error.
- **v1 / py_mutable_default**: I couldn't get an answer from Gemini just now.; attempts: gemini-3.1-flash-lite=client_error.
- **v1 / py_none_method**: I couldn't get an answer from Gemini just now.; attempts: gemini-3.1-flash-lite=client_error.
- **v1 / py_loop**: I couldn't get an answer from Gemini just now.; attempts: gemini-3.1-flash-lite=client_error.
- **v1 / js_undefined**: I couldn't get an answer from Gemini just now.; attempts: gemini-3.1-flash-lite=client_error.
- **v1 / js_string_number**: I couldn't get an answer from Gemini just now.; attempts: gemini-3.1-flash-lite=client_error.
- **v1 / js_equality**: I couldn't get an answer from Gemini just now.; attempts: gemini-3.1-flash-lite=client_error.
- **v1 / js_missing_return**: I couldn't get an answer from Gemini just now.; attempts: gemini-3.1-flash-lite=client_error.
- **v1 / js_block**: I couldn't get an answer from Gemini just now.; attempts: gemini-3.1-flash-lite=client_error.
- **v1 / js_none**: I couldn't get an answer from Gemini just now.; attempts: gemini-3.1-flash-lite=client_error.
- **v1 / js_loop**: I couldn't get an answer from Gemini just now.; attempts: gemini-3.1-flash-lite=client_error.
- **v1 / js_function_call**: I couldn't get an answer from Gemini just now.; attempts: gemini-3.1-flash-lite=client_error.
- **v1 / js_shared_reference**: I couldn't get an answer from Gemini just now.; attempts: gemini-3.1-flash-lite=client_error.
- **v1 / py_assignment_condition**: I couldn't get an answer from Gemini just now.; attempts: gemini-3.1-flash-lite=client_error.
- **v2 / py_name_error**: I couldn't get an answer from Gemini just now.; attempts: gemini-3.1-flash-lite=client_error.
- **v2 / py_type_concat**: I couldn't get an answer from Gemini just now.; attempts: gemini-3.1-flash-lite=client_error.
- **v2 / py_indent**: I couldn't get an answer from Gemini just now.; attempts: gemini-3.1-flash-lite=client_error.
- **v2 / py_missing_key**: I couldn't get an answer from Gemini just now.; attempts: gemini-3.1-flash-lite=client_error.
- **v2 / py_off_by_one**: I couldn't get an answer from Gemini just now.; attempts: gemini-3.1-flash-lite=client_error.
- **v2 / py_missing_return**: I couldn't get an answer from Gemini just now.; attempts: gemini-3.1-flash-lite=client_error.
- **v2 / py_scope**: I couldn't get an answer from Gemini just now.; attempts: gemini-3.1-flash-lite=client_error.
- **v2 / py_mutable_default**: I couldn't get an answer from Gemini just now.; attempts: gemini-3.1-flash-lite=client_error.
- **v2 / py_none_method**: I couldn't get an answer from Gemini just now.; attempts: gemini-3.1-flash-lite=client_error.
- **v2 / py_loop**: I couldn't get an answer from Gemini just now.; attempts: gemini-3.1-flash-lite=client_error.
- **v2 / js_undefined**: I couldn't get an answer from Gemini just now.; attempts: gemini-3.1-flash-lite=client_error.
- **v2 / js_string_number**: I couldn't get an answer from Gemini just now.; attempts: gemini-3.1-flash-lite=client_error.
- **v2 / js_equality**: I couldn't get an answer from Gemini just now.; attempts: gemini-3.1-flash-lite=client_error.
- **v2 / js_missing_return**: I couldn't get an answer from Gemini just now.; attempts: gemini-3.1-flash-lite=client_error.
- **v2 / js_block**: I couldn't get an answer from Gemini just now.; attempts: gemini-3.1-flash-lite=client_error.
- **v2 / js_none**: I couldn't get an answer from Gemini just now.; attempts: gemini-3.1-flash-lite=client_error.
- **v2 / js_loop**: I couldn't get an answer from Gemini just now.; attempts: gemini-3.1-flash-lite=client_error.
- **v2 / js_function_call**: I couldn't get an answer from Gemini just now.; attempts: gemini-3.1-flash-lite=client_error.
- **v2 / js_shared_reference**: I couldn't get an answer from Gemini just now.; attempts: gemini-3.1-flash-lite=client_error.
- **v2 / py_assignment_condition**: I couldn't get an answer from Gemini just now.; attempts: gemini-3.1-flash-lite=client_error.

## Limits

This evaluation uses 20 drafted cases, one author, an automated deterministic leak check, and no user study. An optional automated Gemini judge is not included in these results. The cases are drafts and require author review. A clean leak check does not show that a hint is educationally effective.
