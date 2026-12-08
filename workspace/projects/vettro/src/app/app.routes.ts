import { Routes } from '@angular/router';

export const routes: Routes = [
  {
    path: '',
    pathMatch: 'full',
    title: 'VETTRO - Dirija. Controle. Evolua.',
    loadComponent: () =>
      import('./features/welcome/welcome')
        .then(module => module.Welcome)
  },
  {
    path: 'login',
    title: 'VETTRO - Acesse sua conta',
    loadComponent: () =>
      import('./features/authentication/login/login')
        .then(module => module.Login)
  },
  {
    path: 'dashboard',
    title: 'VETTRO - Início',
    loadComponent: () =>
      import('./features/dashboard/dashboard')
        .then(module => module.Dashboard)
  },
  {
    path: '**',
    redirectTo: ''
  }
];
