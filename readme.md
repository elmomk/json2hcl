# json to hcl

_Note: This script requires the 'python-hcl2' library._
 You can install it using pip: pip install python-hcl2

## Example usage

 1. Create a file named 'example.json' with the following content:
    This new example includes the "include" block with the find_in_parent_folders() function.

```json
 {
   "include": {
     "path": "find_in_parent_folders()"
   },
   "terraform": {
     "source": "git::git@github.com:my-org/terraform-modules.git//vpc?ref=v1.2.0"
   },
   "inputs": {
     "vpc_name": "production-vpc",
     "vpc_cidr": "10.0.0.0/16",
     "enable_dns_support": true,
     "public_subnets": [
       "10.0.1.0/24",
       "10.0.2.0/24"
     ],
     "tags": {
       "project": "web-app",
       "environment": "prod"
     }
   }
 }
```

 2. Run this script:

```bash
python json_to_hcl.py
```

 This will generate a file named 'terragrunt.hcl' in the same directory.
 The 'terragrunt.hcl' file will be formatted correctly for Terragrunt.
