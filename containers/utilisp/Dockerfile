FROM docker.io/library/debian:bookworm-slim@sha256:e67eeead736ff7bbe258ef088bff683635c561b1fcfefad0806c1df4ab49ce0e
RUN apt-get update && apt-get install -y --no-install-recommends gcc-multilib libc6-dev-i386 make && rm -rf /var/lib/apt/lists/*
COPY launch.sh /opt/utilisp/
ENV HOME=/tmp
ENTRYPOINT ["sh","/opt/utilisp/launch.sh"]
