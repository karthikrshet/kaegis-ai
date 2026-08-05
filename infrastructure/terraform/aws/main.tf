terraform {
  required_version = ">= 1.5.0"
  required_providers {
    aws = {
      source  = "hashicorp/aws"
      version = "~> 5.0"
    }
  }
}

provider "aws" {
  region = "us-east-1"
}

# AWS S3 Bucket for Document RAG Storage
resource "aws_s3_bucket" "aegis_storage" {
  bucket = "aegis-ai-documents-bucket"
}

# AWS Secrets Manager
resource "aws_secretsmanager_secret" "aegis_keys" {
  name = "aegis/production/api-keys"
}

# AWS EKS Cluster Placeholder
resource "aws_vpc" "aegis_vpc" {
  cidr_block           = "10.0.0.0/16"
  enable_dns_hostnames = true
  tags = {
    Name = "aegis-vpc"
  }
}
