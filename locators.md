# IlCarro - Login Page Locators

Website: https://icarro-v1.netlify.app/search?page=0&size=10

## Login Form

| Element name | Locator strategy | Locator value |
|---|---|---|
| Email field | NAME | `username` |
| Password field | NAME | `password` |
| Login button (Y'alla!) | CSS_SELECTOR | `button[type='submit']` |
| Registration link (Click here) | CSS_SELECTOR | `a.navigator` |

## HTML Elements

**Email:**
```html
<input name="username" type="email" autocomplete="username">
```

**Password:**
```html
<input name="password" type="password" autocomplete="current-password">
```

**Login button:**
```html
<button class="btn btn--primary" type="submit" disabled>Y'alla!</button>
```

**Registration link:**
```html
<a class="navigator" href="/register">Click here</a>
```


