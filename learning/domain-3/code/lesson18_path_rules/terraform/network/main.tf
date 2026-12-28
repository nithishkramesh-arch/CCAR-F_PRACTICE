resource "aws_s3_bucket" "receipts" {
  bucket = "shop-receipts"
  # missing owner and cost-centre tags: ask Claude to review this file
}
