


docker run -it --gpus '"device=0,1,2,3,4,5,6,7"' \
--name evocua \
-v /mnt/data1/:/data \
--shm-size=512g \
--ipc=host \
-p 22009:22009 \
lmsysorg/sglang:dev /bin/bash