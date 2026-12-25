cask "rex" do
  version "1.0.2,2522"
  sha256 "3da61370f671db9a1da20042e4de7c6da268f5b150583f432358a259b7e4821d"

  url "https://dl.superlogical.com/public/rex-app/stable/Rex-#{version.csv.first}-#{version.csv.second}.dmg"
  name "Rex"
  desc "Terminal emulator and multiplexer"
  homepage "https://www.superlogical.com/rex"

  livecheck do
    url "https://dl.superlogical.com/public/rex-app/stable/appcast.xml"
    strategy :sparkle
  end

  auto_updates true
  depends_on macos: :sequoia

  app "Rex.app"

  zap trash: [
    "~/Library/Application Support/com.superlogical.rex",
    "~/Library/Preferences/com.superlogical.rex.plist",
  ]
end
