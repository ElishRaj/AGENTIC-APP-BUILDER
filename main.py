import argparse
import traceback
import sys

from agent.graph import agent


def main():
    parser=argparse.ArgumentParser(description="Run the enginnering project planner")
    parser.add_argument("--recursion-limit",type=int,default=100,
                        help="Recursion limit for processing (default : 100 )")
    args=parser.parse_args()

    try:
        user_prompt=input("Enter your project description: ")
        result=agent.invoke({"user_prompt":user_prompt},{"recursion_limit":args.recursion_limit})
        print("Final state : ",result)
    except KeyboardInterrupt:
        print("Operation cancelled by user. Exiting...")
        sys.exit(0)
    except Exception as e:
        print(f" Error occurred: {e} ",file=sys.stderr)
        traceback.print_exc()
        sys.exit(1)


if __name__ == "__main__":
    main()
