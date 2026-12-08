import { Component, computed, signal } from '@angular/core';
import { CurrencyPipe, DecimalPipe } from '@angular/common';

interface DashboardVehicle {
  id: number;
  name: string;
  odometer: number;
}

interface DashboardFinancialGoal {
  target: number;
  revenue: number;
}

interface DashboardMaintenanceAlert {
  title: string;
  description: string;
  scheduledOdometer: number;
}

interface DashboardJourneySummary {
  id: number;
  date: string;
  revenue: number;
  expenses: number;
}

@Component({
  selector: 'app-dashboard',
  standalone: true,
  imports: [CurrencyPipe, DecimalPipe],
  templateUrl: './dashboard.html',
  styleUrl: './dashboard.scss',
})
export class Dashboard {
  // Temporary demonstration data.
  // Replace with authenticated API data in future phases.

  readonly demonstrationMode = true;

  readonly driverName = signal('Deja');

  readonly selectedVehicle = signal<DashboardVehicle>({
    id: 1,
    name: 'Fiat Argo 1.0',
    odometer: 74320,
  });

  readonly financialGoal = signal<DashboardFinancialGoal>({
    target: 300,
    revenue: 182,
  });

  readonly maintenanceAlert =
    signal<DashboardMaintenanceAlert | null>({
      title: 'Manutenção em breve',
      description: 'Troca de óleo do motor',
      scheduledOdometer: 75000,
    });

  readonly activeJourney = signal(false);

  readonly pendingSyncCount = signal(0);

  readonly recentJourneys = signal<DashboardJourneySummary[]>([
    {
      id: 1,
      date: '24/04',
      revenue: 182,
      expenses: 67.4,
    },
    {
      id: 2,
      date: '23/04',
      revenue: 210.5,
      expenses: 78.2,
    },
  ]);

  readonly goalProgress = computed(() => {
    const goal = this.financialGoal();

    if (goal.target <= 0) {
      return 0;
    }

    return Math.max(
      0,
      Math.round((goal.revenue / goal.target) * 100),
    );
  });

  readonly goalBarProgress = computed(() =>
    Math.min(100, this.goalProgress()),
  );

  readonly remainingGoal = computed(() => {
    const goal = this.financialGoal();

    return Math.max(0, goal.target - goal.revenue);
  });

  readonly journeyActionLabel = computed(() =>
    this.activeJourney()
      ? 'Continuar jornada'
      : 'Iniciar jornada',
  );

  readonly hasPendingSync = computed(() =>
    this.pendingSyncCount() > 0,
  );

  readonly greeting = computed(() => {
    const hour = new Date().getHours();

    if (hour < 12) {
      return 'Bom dia';
    }

    if (hour < 18) {
      return 'Boa tarde';
    }

    return 'Boa noite';
  });
}
