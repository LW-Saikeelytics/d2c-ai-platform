
import argparse
import sys

from src.config.simulation_config import (
    DEFAULT_CONFIG_PATH,
    load_simulation_config,
)

from src.api.simulation_start_request import (
    SimulationStartRequest,
)

from src.config.environment_settings import (
    load_environment_settings,
)


def main():

    parser = argparse.ArgumentParser(
        description="M14 scheduled simulation runner"
    )

    parser.add_argument(
        "--config",
        default=str(DEFAULT_CONFIG_PATH),
        help="Path to simulation configuration JSON",
    )

    parser.add_argument(
        "--run",
        action="store_true",
        help="Execute simulation (default is dry run)",
    )

    args = parser.parse_args()

    # Load existing configuration and enforce
    # the managed API workload limits.
    config = load_simulation_config(args.config)

    request = SimulationStartRequest.model_validate(
        config.model_dump()
    )

    settings = load_environment_settings()

    print("=" * 70)
    print("M14 - SCHEDULED SIMULATION JOB")
    print("=" * 70)

    print("Environment:", settings.environment)
    print("Scenario:", request.scenario)
    print("Days:", request.days)
    print("Customers:", request.customers)
    print("Seed:", request.seed)

    print(
        "Mode:",
        "EXECUTE" if args.run else "DRY RUN",
    )

    if not args.run:

        print()
        print("Configuration validation: PASSED")
        print("Simulation executed: NO")
        print("SCHEDULED SIMULATION DRY RUN PASSED.")

        return 0

    # Direct managed execution must not bypass
    # the existing API environment safeguards.
    if (
        settings.environment != "development"
        or not settings.simulation_start_enabled
    ):

        print(
            "Scheduled execution is permitted only "
            "in explicitly enabled development mode.",
            file=sys.stderr,
        )

        return 2

    from src.services.managed_execution import (
        run_managed_simulation,
    )

    record, workspace = run_managed_simulation(
        request.to_simulation_config()
    )

    print()
    print("Run ID:", workspace.run_id)
    print("Status:", record["status"])
    print("Exit code:", record["exit_code"])

    if record["status"] != "COMPLETED":

        print(
            "SCHEDULED SIMULATION JOB FAILED.",
            file=sys.stderr,
        )

        return 1

    print()
    print("SCHEDULED SIMULATION JOB PASSED.")

    return 0

if __name__ == "__main__":
    sys.exit(main())