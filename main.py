from runner import Runner

MAX_STEPS = 100
MAX_ATTEMPTS = 50
TASKS = [
    "block_stacking_multiple_basic",
    "block_stacking_multiple_perturbed",
    "block_stacking_single_basic",
    "block_stacking_single_perturbed",
    "mix_color_basic",
    "mix_color_contaminated",
    "mix_color_wronglabel",
    "robot_arm_basic",
    "robot_arm_perturbed",
    "robot_navigation_basic",
    "robot_navigation_perturbed"
]

def main():
    for task in TASKS:
        Runner(task, MAX_STEPS, MAX_ATTEMPTS).run_all()

if __name__ == "__main__":
    main()