class SkillsSync < Formula
  desc "Manage agent skills and sync reviewed revisions between machines"
  homepage "https://github.com/chungweileong94/skills-sync"
  url "https://registry.npmjs.org/@chungwei/skills-sync/-/skills-sync-0.6.0.tgz"
  sha256 "e225b31b9cb8b0bf4714888b8811ca4a8a66d0a3d7bd55c9fd2c5e473ca3383c"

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
