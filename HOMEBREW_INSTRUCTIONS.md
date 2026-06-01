# How to Publish your Homebrew Tap

Homebrew allows users to install your tools directly via `brew install`. To make `brew install RobZombie3434/tap/audio-mta` work, follow these steps:

## Step 1: Create a GitHub Release
1. Push this repository (`audio-mta`) to your GitHub.
2. On your repository page, click **Releases** > **Draft a new release**.
3. Create a new tag `v0.1.0`. Add a title and description, then click **Publish release**.
4. GitHub will automatically create a `v0.1.0.tar.gz` source code archive.

## Step 2: Get the SHA256 of your Release
1. Copy the link to your `.tar.gz` source code archive from the release page.
2. In your terminal, download it and get the sha256 checksum:
   ```bash
   wget https://github.com/RobZombie3434/audio-mta/archive/refs/tags/v0.1.0.tar.gz
   shasum -a 256 v0.1.0.tar.gz
   ```

## Step 3: Create your "Tap" Repository
Homebrew looks for formulas in repositories named `homebrew-<name>`.
1. Create a **new** public repository on GitHub named `homebrew-tap`.
2. Inside that new repository, create a file named `audio-mta.rb`.
3. Copy the contents of `homebrew/audio-mta.rb` (from this project) into that file.
4. Replace `REPLACE_WITH_ACTUAL_SHA256` with the checksum you got in Step 2.
5. Commit and push.

## Step 4: Install!
Anyone can now install your CLI tool by running:
```bash
brew install RobZombie3434/tap/audio-mta
```
