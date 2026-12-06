FROM docker.io/library/debian:bookworm-slim@sha256:e67eeead736ff7bbe258ef088bff683635c561b1fcfefad0806c1df4ab49ce0e
RUN apt-get update && apt-get install -y --no-install-recommends sbcl cl-ppcre cl-babel cl-closer-mop && rm -rf /var/lib/apt/lists/*
ENV HOME=/tmp
COPY start.lisp check.lisp /opt/tao/
ENTRYPOINT ["sbcl","--noinform","--no-sysinit","--no-userinit","--load","/opt/tao/start.lisp"]
