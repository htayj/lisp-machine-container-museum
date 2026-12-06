FROM docker.io/library/debian:bookworm-slim@sha256:e67eeead736ff7bbe258ef088bff683635c561b1fcfefad0806c1df4ab49ce0e
RUN apt-get update && apt-get install -y --no-install-recommends gcc libc6-dev libsdl1.2-dev libncurses-dev python3 patch tigervnc-standalone-server x11-utils xkb-data xfonts-base tini && rm -rf /var/lib/apt/lists/*
COPY launch.py meroko.patch release-6.patch /opt/explorer/
ENTRYPOINT ["/usr/bin/tini","--","python3","/opt/explorer/launch.py"]
