resource "aws_security_group" "open" {
  name = "open-to-world"

  ingress {
    from_port   = 22
    to_port     = 22
    protocol    = "tcp"
    cidr_blocks = ["0.0.0.0/0"]
  }
}

resource "aws_s3_bucket_policy" "public" {
  bucket = "example"
  policy = jsonencode({
    Statement = [{
      Effect = "Allow"
      Principal = "*"
      Action = "s3:GetObject"
      Resource = "*"
    }]
  })
}

resource "aws_db_instance" "db" {
  storage_encrypted = false
  publicly_accessible = true
  deletion_protection = false
}

resource "aws_s3_bucket" "public_acl" {
  bucket = "example-public-acl"
  acl    = "public-read"
}
