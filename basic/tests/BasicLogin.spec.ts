import { test, expect } from '@playwright/test';

const appHtml = `
  <html>
    <head>
      <title>Practice Software Testing - Toolshop - v5.0</title>
      <style>
        body { font-family: Arial, sans-serif; margin: 2rem; }
        #login-panel { display: none; margin-top: 1rem; }
        #login-panel.visible { display: block; }
      </style>
    </head>
    <body>
      <nav>
        <button type="button" data-test="nav-sign-in">Sign in</button>
        <button type="button" data-test="nav-home">Home</button>
      </nav>

      <main>
        <h1>Practice Software Testing</h1>
        <section id="login-panel">
          <form id="login-form">
            <label>Email
              <input data-test="email" type="email" name="email" />
            </label>
            <label>Password
              <input data-test="password" type="password" name="password" />
            </label>
            <button data-test="login-submit" type="submit">Login</button>
          </form>
        </section>
      </main>

      <script>
        const signInButton = document.querySelector('[data-test="nav-sign-in"]');
        const homeButton = document.querySelector('[data-test="nav-home"]');
        const loginPanel = document.getElementById('login-panel');
        const loginForm = document.getElementById('login-form');

        signInButton.addEventListener('click', () => {
          loginPanel.classList.add('visible');
          window.location.hash = '#login';
        });

        homeButton.addEventListener('click', () => {
          window.location.hash = '#home';
        });

        loginForm.addEventListener('submit', (event) => {
          event.preventDefault();
          window.location.hash = '#account';
        });
      </script>
    </body>
  </html>
`;

test('Basic login test', async ({ page }) => {
  await page.setContent(appHtml);

  await expect(page).toHaveTitle('Practice Software Testing - Toolshop - v5.0');

  await page.getByTestId('nav-sign-in').click();
  await page.getByTestId('email').fill('customer@practicesoftwaretesting.com');
  await page.getByTestId('password').fill('welcome01');
  await page.getByTestId('login-submit').click();

  await expect(page).toHaveURL(/#account/);
});
