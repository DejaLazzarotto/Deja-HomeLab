import { registerLocaleData } from '@angular/common';
import localePt from '@angular/common/locales/pt';
import { LOCALE_ID } from '@angular/core';
import { ComponentFixture, TestBed } from '@angular/core/testing';

import { Dashboard } from './dashboard';

registerLocaleData(localePt, 'pt-BR');

describe('Dashboard', () => {
  let component: Dashboard;
  let fixture: ComponentFixture<Dashboard>;
  let element: HTMLElement;

  function normalizeText(value: string | null | undefined): string {
    return (value ?? '').replace(/\s+/g, ' ').trim();
  }

  function find(selector: string): HTMLElement | null {
    return element.querySelector<HTMLElement>(selector);
  }

  function text(selector: string): string {
    return normalizeText(find(selector)?.textContent);
  }

  async function refresh(): Promise<void> {
    fixture.detectChanges();
    await fixture.whenStable();
  }

  beforeEach(async () => {
    await TestBed.configureTestingModule({
      imports: [Dashboard],
      providers: [
        {
          provide: LOCALE_ID,
          useValue: 'pt-BR',
        },
      ],
    }).compileComponents();

    fixture = TestBed.createComponent(Dashboard);
    component = fixture.componentInstance;
    element = fixture.nativeElement as HTMLElement;

    await refresh();
  });

  // Component and driver identification

  it('should create the dashboard component', () => {
    expect(component).toBeTruthy();
  });

  it('should display the greeting and driver name', () => {
    const greeting = text('.dashboard-greeting h1');

    expect(greeting).toContain(component.greeting());
    expect(greeting).toContain(component.driverName());
    expect(greeting).toContain('Deja');
  });

  // Selected vehicle

  it('should display the selected vehicle', () => {
    expect(
      text('.dashboard-vehicle-info strong'),
    ).toBe('Fiat Argo 1.0');
  });

  it('should format the vehicle odometer using pt-BR', () => {
    expect(
      text('.dashboard-vehicle-info span'),
    ).toBe('Hodômetro: 74.320 km');
  });

  // Daily financial goal

  it('should display the daily financial goal', () => {
    expect(
      text('.dashboard-goal-value'),
    ).toBe('R$ 300,00');

    expect(
      text('.dashboard-goal-revenue'),
    ).toContain('R$ 182,00');
  });

  it('should calculate the financial goal progress', () => {
    expect(component.goalProgress()).toBe(61);
    expect(component.goalBarProgress()).toBe(61);

    expect(
      find('.dashboard-progress')
        ?.getAttribute('aria-valuenow'),
    ).toBe('61');

    expect(
      find('.dashboard-progress-fill')?.style.width,
    ).toBe('61%');
  });

  it('should calculate the remaining financial goal', () => {
    expect(component.remainingGoal()).toBe(118);

    expect(
      text('.dashboard-goal-remaining'),
    ).toBe('Faltam R$ 118,00');
  });

  it('should limit the visual progress bar to 100 percent', async () => {
    component.financialGoal.set({
      target: 300,
      revenue: 450,
    });

    await refresh();

    expect(component.goalProgress()).toBe(150);
    expect(component.goalBarProgress()).toBe(100);

    expect(
      find('.dashboard-progress-fill')?.style.width,
    ).toBe('100%');
  });

  it('should safely handle a zero financial goal', async () => {
    component.financialGoal.set({
      target: 0,
      revenue: 182,
    });

    await refresh();

    expect(component.goalProgress()).toBe(0);
    expect(component.goalBarProgress()).toBe(0);
    expect(component.remainingGoal()).toBe(0);
  });

  it('should identify when the financial goal is achieved', async () => {
    component.financialGoal.set({
      target: 300,
      revenue: 300,
    });

    await refresh();

    expect(component.goalProgress()).toBe(100);
    expect(component.remainingGoal()).toBe(0);

    expect(
      text('.dashboard-goal-remaining'),
    ).toBe('Meta atingida!');
  });

  // Journey status

  it('should display the start journey action', () => {
    expect(component.activeJourney()).toBe(false);

    expect(
      text('.dashboard-action:first-child span'),
    ).toBe('Iniciar jornada');
  });

  it('should display the continue journey action when active', async () => {
    component.activeJourney.set(true);

    await refresh();

    expect(component.journeyActionLabel()).toBe(
      'Continuar jornada',
    );

    expect(
      text('.dashboard-action:first-child span'),
    ).toBe('Continuar jornada');
  });

  it('should conditionally display the active journey status', async () => {
    expect(
      find('.dashboard-active-journey'),
    ).toBeNull();

    component.activeJourney.set(true);

    await refresh();

    expect(
      text('.dashboard-active-journey'),
    ).toBe('Jornada em andamento');

    component.activeJourney.set(false);

    await refresh();

    expect(
      find('.dashboard-active-journey'),
    ).toBeNull();
  });

  // Synchronization

  it('should hide the synchronization notice when there are no pending records', () => {
    expect(component.pendingSyncCount()).toBe(0);
    expect(component.hasPendingSync()).toBe(false);

    expect(
      find('.dashboard-sync'),
    ).toBeNull();
  });

  it('should display pending synchronization records', async () => {
    component.pendingSyncCount.set(3);

    await refresh();

    expect(component.hasPendingSync()).toBe(true);

    expect(
      text('.dashboard-sync'),
    ).toBe(
      '3 registro(s) aguardando sincronização.',
    );
  });

  // Maintenance

  it('should display the maintenance alert', () => {
    expect(
      text('.dashboard-maintenance-info strong'),
    ).toBe('Manutenção em breve');

    expect(
      text('.dashboard-maintenance-info span'),
    ).toBe('Troca de óleo do motor');

    expect(
      text('.dashboard-maintenance-info small'),
    ).toBe('Prevista para: 75.000 km');
  });

  it('should hide the maintenance alert when unavailable', async () => {
    component.maintenanceAlert.set(null);

    await refresh();

    expect(
      find('.dashboard-maintenance-alert'),
    ).toBeNull();
  });

  // Recent journeys

  it('should display the recent journeys', () => {
    const journeys = element.querySelectorAll(
      '.dashboard-journey-row',
    );

    expect(journeys.length).toBe(2);

    expect(
      text('#dashboard-recent-title'),
    ).toBe('Últimas jornadas');
  });

  it('should calculate and display the recent journey results', () => {
    const results = Array.from(
      element.querySelectorAll(
        '.dashboard-journey-result',
      ),
    ).map((item) => normalizeText(item.textContent));

    expect(results).toEqual([
      'R$ 114,60',
      'R$ 132,30',
    ]);
  });

  it('should identify a negative journey result', async () => {
    component.recentJourneys.set([
      {
        id: 1,
        date: '24/04',
        revenue: 50,
        expenses: 80,
      },
    ]);

    await refresh();

    const result = find('.dashboard-journey-result');

    expect(result).toBeTruthy();

    expect(
      result?.classList.contains('dashboard-negative'),
    ).toBe(true);

    expect(
      normalizeText(result?.textContent),
    ).toContain('30,00');
  });

  it('should display the empty state when there are no recent journeys', async () => {
    component.recentJourneys.set([]);

    await refresh();

    expect(
      element.querySelectorAll('.dashboard-journey-row').length,
    ).toBe(0);

    expect(
      text('.dashboard-empty'),
    ).toBe('Nenhuma jornada registrada.');
  });

  // Main navigation

  it('should display the five main navigation items', () => {
    const navigation = Array.from(
      element.querySelectorAll(
        '.dashboard-nav-item span',
      ),
    ).map((item) => normalizeText(item.textContent));

    expect(navigation).toEqual([
      'Início',
      'Financeiro',
      'Veículo',
      'Manutenção',
      'Mais',
    ]);

    expect(
      find('.dashboard-nav-active')
        ?.getAttribute('aria-current'),
    ).toBe('page');
  });

  // Demonstration mode

  it('should identify the demonstration data', () => {
    expect(component.demonstrationMode).toBe(true);

    expect(
      text('.dashboard-demo'),
    ).toBe('Dados demonstrativos');
  });

  // Unavailable operations

  it('should keep unavailable operations disabled', () => {
    const selectors = [
      '.dashboard-notifications',
      '.dashboard-vehicle',
      '.dashboard-action',
      '.dashboard-maintenance-alert',
      '.dashboard-view-all',
      '.dashboard-nav-item:not(.dashboard-nav-active)',
    ];

    for (const selector of selectors) {
      const buttons = Array.from(
        element.querySelectorAll<HTMLButtonElement>(
          selector,
        ),
      );

      expect(buttons.length).toBeGreaterThan(0);

      for (const button of buttons) {
        expect(button.disabled).toBe(true);
      }
    }
  });
});
