import { Component } from '@angular/core';
import { ComponentFixture, TestBed } from '@angular/core/testing';
import { By } from '@angular/platform-browser';
import { provideRouter, Router, RouterLink } from '@angular/router';

import { Welcome } from './welcome';

@Component({
  standalone: true,
  template: '',
})
class LoginTestComponent {}

describe('Welcome', () => {
  let component: Welcome;
  let fixture: ComponentFixture<Welcome>;
  let router: Router;

  beforeEach(async () => {
    await TestBed.configureTestingModule({
      imports: [Welcome],
      providers: [
        provideRouter([
          {
            path: 'login',
            component: LoginTestComponent,
          },
        ]),
      ],
    }).compileComponents();

    router = TestBed.inject(Router);

    fixture = TestBed.createComponent(Welcome);
    component = fixture.componentInstance;

    fixture.detectChanges();
    await fixture.whenStable();
  });

  it('should create the welcome component', () => {
    expect(component).toBeTruthy();
  });

  it('should display the VETTRO logo', () => {
    const element = fixture.nativeElement as HTMLElement;
    const logo = element.querySelector<HTMLImageElement>(
      '.welcome-logo',
    );

    expect(logo).toBeTruthy();
    expect(logo?.getAttribute('alt')).toBe('VETTRO');
    expect(logo?.getAttribute('src')).toBe(
      'assets/brand/vettro-logo-640.png',
    );
  });

  it('should display the institutional slogan', () => {
    const element = fixture.nativeElement as HTMLElement;
    const slogan = element.querySelector('.welcome-slogan');

    expect(slogan?.textContent?.trim()).toBe(
      'Dirija. Controle. Evolua.',
    );
  });

  it('should display the installation instructions', () => {
    const element = fixture.nativeElement as HTMLElement;
    const section = element.querySelector('.welcome-install');
    const heading = element.querySelector('#install-title');

    expect(section).toBeTruthy();
    expect(heading?.textContent?.trim()).toBe(
      'Tenha o VETTRO sempre à mão',
    );
    expect(section?.textContent).toContain('Como instalar:');
  });

  it('should display Android installation instructions', () => {
    const element = fixture.nativeElement as HTMLElement;

    const platforms = Array.from(
      element.querySelectorAll('.install-platform'),
    );

    const android = platforms.find(
      (platform) =>
        platform.querySelector('strong')?.textContent?.trim() ===
        'Android',
    );

    expect(android).toBeTruthy();
    expect(android?.textContent).toContain('Instalar aplicativo');
    expect(android?.textContent).toContain('Adicionar à tela inicial');
  });

  it('should display iPhone installation instructions', () => {
    const element = fixture.nativeElement as HTMLElement;

    const platforms = Array.from(
      element.querySelectorAll('.install-platform'),
    );

    const iphone = platforms.find(
      (platform) =>
        platform.querySelector('strong')?.textContent?.trim() ===
        'iPhone',
    );

    expect(iphone).toBeTruthy();
    expect(iphone?.textContent).toContain('Safari');
    expect(iphone?.textContent).toContain('Compartilhar');
    expect(iphone?.textContent).toContain('Adicionar à Tela de Início');
  });

  it('should display the start button', () => {
    const element = fixture.nativeElement as HTMLElement;

    const button = element.querySelector<HTMLButtonElement>(
      '.welcome-button',
    );

    expect(button).toBeTruthy();
    expect(button?.textContent?.trim()).toBe('Começar');
    expect(button?.disabled).toBe(false);
  });

  it('should configure the start button to navigate to login', () => {
    const button = fixture.debugElement.query(
      By.css('.welcome-button'),
    );

    const routerLink = button.injector.get(RouterLink);

    expect(routerLink.urlTree?.toString()).toBe('/login');
  });

  it('should navigate to login when clicking the start button', async () => {
    const element = fixture.nativeElement as HTMLElement;

    const button = element.querySelector<HTMLButtonElement>(
      '.welcome-button',
    );

    expect(button).toBeTruthy();

    button!.click();

    await fixture.whenStable();

    expect(router.url).toBe('/login');
  });
});
