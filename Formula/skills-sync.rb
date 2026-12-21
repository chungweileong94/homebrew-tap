class SkillsSync < Formula
  desc "Manage agent skills and sync reviewed revisions between machines"
  homepage "https://github.com/chungweileong94/skills-sync"
  url "https://registry.npmjs.org/@chungwei/skills-sync/-/skills-sync-0.5.0.tgz"
  sha256 "299f543bb6f94ac277ed8cca9ca539661ff4b79d1f0f25d2330210f66b7be72b"

  depends_on "node@24"

  def install
    system "npm", "install", *std_npm_args
    node = Formula["node@24"].opt_bin/"node"
    cli = libexec/"lib/node_modules/@chungwei/skills-sync/dist/skills-sync"
    (bin/"skills-sync").write <<~SH
      #!/bin/sh
      exec "#{node}" "#{cli}" "$@"
    SH
    bin.install_symlink "skills-sync" => "ss"
  end

  test do
    assert_equal version.to_s, shell_output("#{bin}/skills-sync --version").strip
    assert_match "Vercel skills", shell_output("#{bin}/ss --help")
  end
end
