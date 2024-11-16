# notes
Simple note app

## Frontend
* React
* Redux
* Typescript
* @mui/material
More details is [here](services/web/spa/README.md)

## Backemnd
* Python Flask
* flask_sqlalchemy

## Container
Docker as basic container engine

Start services
```bash
systemctl start containerd
systemctl start docker
```
Start the container:
```bash
docker-compose up
```

Attach to container:
```bash
docker run -it notes_next_web bash
```
where `notes_next_web` is the name of running container