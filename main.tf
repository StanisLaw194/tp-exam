terraform {
  required_providers {
    docker = {
      source  = "kreuzwerker/docker"
      version = "4.6.0"
    }
  }
}

provider "docker" {}

variable "image_name" {
  description = "Назва образу Docker Hub разом із тегом"
  type        = string
}

resource "docker_image" "app" {
  name         = var.image_name
  platform     = "linux/amd64"
  keep_locally = true
}

resource "docker_container" "app" {
  name     = "tp-exam"
  image    = docker_image.app.image_id
  platform = "linux/amd64"

  stdin_open = true
  tty        = true

  start    = false
  must_run = false
}

output "container_name" {
  value = docker_container.app.name
}