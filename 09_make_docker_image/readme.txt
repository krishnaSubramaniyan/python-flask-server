save docker image in xz archive
docker save image:tag | xz -9 > image.tar.xz

load docker image
docker load -i image.tar.xz
