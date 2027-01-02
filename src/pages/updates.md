Release client updates
New client versions can be handed out through GitHub Releases, without paid hosting. This page is for whoever publishes the client.

## Once

1. Create a public GitHub repository with the **Add a README file** box ticked.
2. Turn on two-factor authentication for the account.

## For every version

1. Start `Publisher.exe`, choose the client folder, enter the repository and what is new.
2. Press the build button. A folder with files and a GitHub page open.
3. On the page, click the **Attach binaries** strip below the description and choose every file from the version folder.
4. Wait for the upload and press **Publish release**.

| File | Purpose |
|---|---|
| `client-N.zip` | The whole client, for new players |
| `changes-N.zip` | Only what changed, appears from the second version on |
| `update.txt` | List of files and a signature |

## The secret key

Every release is signed with a key stored on the publisher's computer. The launcher installs only what this key has signed.

!!! danger "Back up the key"
    Without it, players can't get new versions. Anyone who has it can release updates in your name.

## Check versions on a server

You don't need to do anything: a server doesn't let in a client that doesn't match it, and the player gets a message.

Your own scripts can ask `GetClientVersion()`:

```lua
local version = GetClientVersion()
```
