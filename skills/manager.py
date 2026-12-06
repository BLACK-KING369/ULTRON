
from skills.calculator_skill import run as calculator
from skills.app_skill import run as app
from skills.browser_skill import run as browser
from skills.file_skill import run as files
from skills.typing_skill import run as typing
from skills.control_skill import run as control


def execute_skill(command):

    skills = [
        files,
        browser,
        typing,
        control,
        calculator,
        app
    ]

    for skill in skills:
        result = skill(command)

        if result:
            return result

    return None
