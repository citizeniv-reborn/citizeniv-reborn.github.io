Interfaces in HTML
Menus, lists and windows are ordinary web pages. They are drawn over the game and talk to your script.

## Add a page

```lua
-- __resource.lua
ui_page 'html/index.html'
files { 'html/index.html', 'html/style.css', 'html/app.js' }
client_script 'client.lua'
```

## From Lua to the page

```lua
SendNUIMessage({ action = 'open', money = 250 })
```

```js
window.addEventListener('message', function (event) {
	if (event.data.action === 'open') {
		document.getElementById('money').textContent = event.data.money;
		document.body.style.display = 'block';
	}
});
```

## From the page to Lua

The page sends a request to `http://resource_name/callback_name`:

```js
function send(name, data) {
	var r = new XMLHttpRequest();
	r.open('POST', 'http://shop/' + name);
	r.send(JSON.stringify(data));
}
send('close', {});
```

```lua
RegisterNUICallback('close', function(data, cb)
	SetNuiFocus(false)
	cb('ok')            -- always answer
end)
```

## Mouse and keyboard

`SetNuiFocus(true, true)` gives the keyboard and the mouse to the page. The game gets no input meanwhile. Don't forget to give it back with `SetNuiFocus(false)`.

## Tips

- The page is loaded all the time. Hide it with `display: none` until it is needed.
- Keep the background of `body` transparent, or it covers the game.
- The browser inside the client is old. Test new CSS and JavaScript features in the game, not only in your own browser.
- Insert text from players with `textContent`, not `innerHTML`. Otherwise somebody can put code into a nickname or a message.
- Don't send messages every frame if nothing has changed.
