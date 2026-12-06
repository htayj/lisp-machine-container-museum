let
  source = builtins.fetchTarball {
    url = "https://codeload.github.com/NixOS/nixpkgs/tar.gz/3ec636362e1816bc2f0888fa0fa2c69f1bc9e504";
    sha256 = "sha256-rZLrzrC6i+jnTAlvPZHogKDulY7WWDEv9hJeHieO7Zw=";
  };
  pkgs = import source {
    system = "x86_64-linux";
    config.allowUnfreePredicate = pkg:
      builtins.elem (pkg.pname or "") [ "font-bh-100dpi" "font-bh-lucidatypewriter-100dpi" ];
  };
  console = pkgs.writeShellScriptBin "console" ''
    exec ${pkgs.x3270}/bin/c3270 -model 3279-2 127.0.0.1:3270
  '';
  launcher = pkgs.writeShellScript "mts-utilisp" ''
    set -eu
    umask 077
    cd /machine
    echo "db75114f6af755d4b6a012b7ba9b64ef500262d970ef61e0cce39ac7d268b4c2  /media/d6.0A.zip" | ${pkgs.coreutils}/bin/sha256sum -c -
    ${pkgs.unzip}/bin/unzip -q /media/d6.0A.zip 'mts/d6.0A/Disks/*.dsk' 'mts/d6.0A/Tapes/cmd001.aws' 'mts/d6.0A/Units/*.txt'
    cd mts/d6.0A
    exec ${pkgs.hercules}/bin/hercules -f ${./hercules.cnf}
  '';
in
pkgs.dockerTools.buildLayeredImage {
  name = "localhost/museum/mts-utilisp";
  tag = "d6.0a";
  maxLayers = 2;
  contents = [ console pkgs.dockerTools.fakeNss pkgs.iana-etc ];
  config = {
    Entrypoint = [ launcher ];
    Env = [ "PATH=/bin" "HOME=/tmp" "TERM=xterm" "TERMINFO_DIRS=${pkgs.ncurses}/share/terminfo" ];
  };
}
