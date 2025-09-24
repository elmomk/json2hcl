import json
from hcl2.api import reverse_transform, writes


def generate_terragrunt_hcl(json_file_path, output_file_path):
    """
    Reads a JSON file, converts its content to HCL2 using the hcl2 library,
    and writes to a new file.

    This version uses hcl2.reverse_transform and hcl2.writes for conversion.

    Args:
        json_file_path (str): The path to the input JSON file.
        output_file_path (str): The path to the output terragrunt.hcl file.
    """
    try:
        with open(json_file_path, "r") as f:
            json_data = json.load(f)

        hcl_content = ""

        # Check for the 'include' block and handle it separately for find_in_parent_folders()
        if (
            "include" in json_data
            and "path" in json_data["include"]
            and json_data["include"]["path"] == "find_in_parent_folders()"
        ):
            hcl_content += "include {\n"
            hcl_content += "  path = find_in_parent_folders()\n"
            hcl_content += "}\n\n"

            # Remove the include block from the JSON data to avoid duplication
            del json_data["include"]

        # Convert the remaining Python dictionary to an HCL2 Abstract Syntax Tree (AST)
        # using hcl2.reverse_transform.
        hcl_ast = reverse_transform(json_data)

        # Use hcl2.writes to convert the AST to a formatted HCL2 string.
        hcl_content += writes(hcl_ast)

        with open(output_file_path, "w") as f:
            f.write(hcl_content)

        print(f"Successfully generated {output_file_path} from {json_file_path}.")

    except FileNotFoundError:
        print(f"Error: The file {json_file_path} was not found.")
    except json.JSONDecodeError:
        print(f"Error: The file {json_file_path} is not a valid JSON file.")
    except Exception as e:
        print(f"An unexpected error occurred: {e}")


if __name__ == "__main__":
    # Note: This script requires the 'python-hcl2' library.
    # You can install it using pip: pip install python-hcl2

    # Example usage:
    # 1. Create a file named 'example.json' with the following content:
    #    This new example includes the "include" block with the find_in_parent_folders() function.
    #
    # {
    #   "include": {
    #     "path": "find_in_parent_folders()"
    #   },
    #   "terraform": {
    #     "source": "git::git@github.com:my-org/terraform-modules.git//vpc?ref=v1.2.0"
    #   },
    #   "inputs": {
    #     "vpc_name": "production-vpc",
    #     "vpc_cidr": "10.0.0.0/16",
    #     "enable_dns_support": true,
    #     "public_subnets": [
    #       "10.0.1.0/24",
    #       "10.0.2.0/24"
    #     ],
    #     "tags": {
    #       "project": "web-app",
    #       "environment": "prod"
    #     }
    #   }
    # }
    #
    # 2. Run this script:
    #    python json_to_hcl2.py
    #
    # This will generate a file named 'terragrunt.hcl' in the same directory.
    # The 'terragrunt.hcl' file will be formatted correctly for Terragrunt.

    generate_terragrunt_hcl("example.json", "terragrunt.hcl")
