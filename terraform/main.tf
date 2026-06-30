# INTENTIONALLY INSECURE FOR SECURITY SCANNER TESTING
provider "aws" {
  region     = "us-east-1"
  access_key = "AKIAEXAMPLE1234567890"
  secret_key = "aws_secret_example_placeholder"
}

resource "aws_s3_bucket" "public_bucket" {
  bucket = "vulnshop-public-demo-bucket"
  acl    = "public-read"
}

resource "aws_security_group" "open" {
  name = "vulnshop-open"
  ingress {
    from_port = 0
    to_port = 65535
    protocol = "tcp"
    cidr_blocks = ["0.0.0.0/0"]
  }
}
