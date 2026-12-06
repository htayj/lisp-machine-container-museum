FROM docker.io/library/debian:bookworm-slim@sha256:e67eeead736ff7bbe258ef088bff683635c561b1fcfefad0806c1df4ab49ce0e
RUN apt-get update && apt-get install -y --no-install-recommends g++ bzip2 rcs && rm -rf /var/lib/apt/lists/*
COPY probe.sh /opt/e3/
ENTRYPOINT ["sh","/opt/e3/probe.sh"]
