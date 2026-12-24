import { test, expect } from '@playwright/test';

test('Home page validation', async ({ page }) => {
 page.goto("https://practicesoftwaretesting.com/");

  await page.getByTestId('nav-sign-in').click();
  await page.getByTestId('email').fill('customer@practicesoftwaretesting.com');
  await page.getByTestId('password').fill('welcome01');
  await page.getByTestId('login-submit').click();

  await page.getByTestId('nav-home').click();
  await expect(page).toHaveURL("https://practicesoftwaretesting.com/");

  // identify listed elements on the home page
  const listadoInicial = page.getByTestId('product-name');
  await expect(listadoInicial. first()).not.toHaveText('');
  const listadoSinOrdenar = await listadoInicial.first().innerText();
  console.log('Listado inicial: ', listadoSinOrdenar);
  
  
  // click on sort functionality
  await page.getByTestId('sort').selectOption({label: 'Name (A - Z)'});

  // validate sorted elements on the home page
  const listadoOrdenado = page.getByTestId('product-name');
  await expect(listadoOrdenado.first()).not.toHaveText('listadoSinOrdenar');
  const listadoOrdenadoTexto = await listadoOrdenado.allTextContents();
  console.log('Listado ordenado: ', listadoOrdenadoTexto);

  // validate sorted elements on the home page
  
  // obtain homepage elements text
  const titulosIniciales = (await listadoordenado.allTextContents()).map((text) => text.trim());
});