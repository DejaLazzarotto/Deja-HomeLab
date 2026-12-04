import {
  ChangeDetectionStrategy,
  Component,
  computed,
  effect,
  inject,
  input,
  signal,
  untracked,
} from '@angular/core';

import { HttpClient, HttpParams } from '@angular/common/http';
import { FormsModule } from '@angular/forms';
import { DatePipe, DecimalPipe } from '@angular/common';
import { firstValueFrom } from 'rxjs';

interface AccessUserSummary {
  user_id: string;
  user_name: string;
  first_access: string;
  last_access: string;
  total_events: number;
  app_opens: number;
  logins: number;
  photos_viewed: number;
  videos_played: number;
  albums_viewed: number;
  people_viewed: number;
  recently_active: boolean;
}

interface AccessDailySummary {
  date: string;
  total_events: number;
  active_users: number;
  app_opens: number;
}

interface AccessMonitoringSummary {
  period_start: string;
  period_end: string;
  total_users: number;
  recently_active_users: number;
  total_events: number;
  app_opens: number;
  logins: number;
  photos_viewed: number;
  videos_played: number;
  albums_viewed: number;
  people_viewed: number;
  users: AccessUserSummary[];
  daily_activity: AccessDailySummary[];
}

interface AccessEvent {
  id: string;
  user_id: string;
  user_name: string;
  event_type: string;
  resource_id: string | null;
  resource_name: string | null;
  device_type: string | null;
  created_at: string;
}

interface AccessEventPage {
  items: AccessEvent[];
  page: number;
  page_size: number;
  total: number;
  total_pages: number;
}

const EVENT_LABELS: Record<string, string> = {
  app_open: 'Abertura do aplicativo',
  login: 'Login',
  logout: 'Saída',
  photo_view: 'Visualização de foto',
  video_play: 'Reprodução de vídeo',
  album_view: 'Abertura de álbum',
  person_view: 'Abertura de pessoa',
  dates_view: 'Navegação por datas',
  favorite_add: 'Inclusão de favorito',
  favorite_remove: 'Remoção de favorito',
};

@Component({
  selector: 'app-access-monitoring',
  standalone: true,
  imports: [FormsModule, DatePipe, DecimalPipe],
  templateUrl: './access-monitoring.html',
  styleUrls: [
    './access-monitoring.scss',
    './access-monitoring-details.scss',
  ],
  changeDetection: ChangeDetectionStrategy.OnPush,
})
export class AccessMonitoringComponent {
  private readonly http = inject(HttpClient);

  private readonly endpoint = '/api/fotos/accesses';

  readonly organizationId = input('');
  readonly tenantId = input('');
  readonly environmentId = input('');

  readonly days = signal(30);
  readonly selectedUserId = signal('');
  readonly selectedEventType = signal('');

  readonly summary = signal<AccessMonitoringSummary | null>(null);
  readonly events = signal<AccessEvent[]>([]);

  readonly page = signal(1);
  readonly pageSize = 25;
  readonly total = signal(0);
  readonly totalPages = signal(0);

  readonly summaryLoading = signal(false);
  readonly historyLoading = signal(false);

  readonly summaryError = signal<string | null>(null);
  readonly historyError = signal<string | null>(null);

  readonly lastUpdated = signal<Date | null>(null);

  private summaryRequestVersion = 0;
  private historyRequestVersion = 0;

  readonly eventOptions = Object.entries(EVENT_LABELS).map(
    ([value, label]) => ({ value, label }),
  );

  readonly indicators = computed(() => {
    const data = this.summary();

    return [
      {
        label: 'Usuários ativos',
        value: data?.total_users ?? 0,
        icon: 'users',
        color: 'blue',
      },
      {
        label: 'Atividade recente',
        value: data?.recently_active_users ?? 0,
        icon: 'activity',
        color: 'green',
      },
      {
        label: 'Aberturas do aplicativo',
        value: data?.app_opens ?? 0,
        icon: 'smartphone',
        color: 'purple',
      },
      {
        label: 'Fotos visualizadas',
        value: data?.photos_viewed ?? 0,
        icon: 'image',
        color: 'orange',
      },
      {
        label: 'Reproduções de vídeos',
        value: data?.videos_played ?? 0,
        icon: 'video',
        color: 'red',
      },
      {
        label: 'Álbuns acessados',
        value: data?.albums_viewed ?? 0,
        icon: 'folder',
        color: 'teal',
      },
      {
        label: 'Pessoas acessadas',
        value: data?.people_viewed ?? 0,
        icon: 'person',
        color: 'indigo',
      },
      {
        label: 'Total de atividades',
        value: data?.total_events ?? 0,
        icon: 'chart',
        color: 'slate',
      },
    ];
  });

  readonly dailyActivity = computed(() =>
    this.summary()?.daily_activity ?? [],
  );

  readonly maxDailyActivity = computed(() =>
    Math.max(
      1,
      ...this.dailyActivity().map((item) => item.total_events),
    ),
  );

  readonly rankedUsers = computed(() =>
    [...(this.summary()?.users ?? [])].sort(
      (left, right) => right.total_events - left.total_events,
    ),
  );

  readonly maxUserActivity = computed(() =>
    Math.max(
      1,
      ...this.rankedUsers().map((user) => user.total_events),
    ),
  );

  readonly recentUsers = computed(() =>
    this.rankedUsers().filter((user) => user.recently_active),
  );

  readonly activityDistribution = computed(() => {
    const data = this.summary();

    if (!data) {
      return [];
    }

    const known = [
      { label: 'Fotos', value: data.photos_viewed, color: '#3b82f6' },
      { label: 'Vídeos', value: data.videos_played, color: '#ef4444' },
      { label: 'Álbuns', value: data.albums_viewed, color: '#14b8a6' },
      { label: 'Pessoas', value: data.people_viewed, color: '#8b5cf6' },
      { label: 'Aberturas', value: data.app_opens, color: '#f59e0b' },
      { label: 'Logins', value: data.logins, color: '#64748b' },
    ];

    const knownTotal = known.reduce(
      (total, item) => total + item.value,
      0,
    );

    const categories = [
      ...known,
      {
        label: 'Outras atividades',
        value: Math.max(0, data.total_events - knownTotal),
        color: '#94a3b8',
      },
    ];

    const total = Math.max(1, data.total_events);

    return categories.map((item) => ({
      ...item,
      percentage: (item.value / total) * 100,
    }));
  });

  readonly distributionGradient = computed(() => {
    let offset = 0;

    const segments = this.activityDistribution()
      .filter((item) => item.value > 0)
      .map((item) => {
        const start = offset;
        offset += item.percentage;

        return `${item.color} ${start}% ${offset}%`;
      });

    return segments.length
      ? `conic-gradient(${segments.join(', ')})`
      : 'conic-gradient(#e2e8f0 0% 100%)';
  });

  constructor() {
    effect(() => {
      this.organizationId();
      this.tenantId();
      this.environmentId();
      this.days();

      untracked(() => {
        this.selectedUserId.set('');
        this.page.set(1);

        this.summary.set(null);
        this.events.set([]);
        this.total.set(0);
        this.totalPages.set(0);
        this.lastUpdated.set(null);

        void this.refresh();
      });
    });
  }

  private scopeParams(): HttpParams {
    let params = new HttpParams().set('days', this.days());

    if (this.organizationId()) {
      params = params.set('organization_id', this.organizationId());
    }

    if (this.tenantId()) {
      params = params.set('tenant_id', this.tenantId());
    }

    if (this.environmentId()) {
      params = params.set('environment_id', this.environmentId());
    }

    return params;
  }

  async refresh(): Promise<void> {
    await Promise.all([
      this.loadSummary(),
      this.loadHistory(),
    ]);
  }

  async loadSummary(): Promise<void> {
    const version = ++this.summaryRequestVersion;

    this.summaryLoading.set(true);
    this.summaryError.set(null);

    try {
      const response = await firstValueFrom(
        this.http.get<AccessMonitoringSummary>(
          `${this.endpoint}/summary`,
          { params: this.scopeParams() },
        ),
      );

      if (version !== this.summaryRequestVersion) {
        return;
      }

      this.summary.set(response);
      this.lastUpdated.set(new Date());
    } catch {
      if (version === this.summaryRequestVersion) {
        this.summaryError.set(
          'Não foi possível carregar os indicadores de acesso.',
        );
      }
    } finally {
      if (version === this.summaryRequestVersion) {
        this.summaryLoading.set(false);
      }
    }
  }

  async loadHistory(): Promise<void> {
    const version = ++this.historyRequestVersion;

    this.historyLoading.set(true);
    this.historyError.set(null);

    let params = this.scopeParams()
      .set('page', this.page())
      .set('page_size', this.pageSize);

    if (this.selectedUserId()) {
      params = params.set('user_id', this.selectedUserId());
    }

    if (this.selectedEventType()) {
      params = params.set('event_type', this.selectedEventType());
    }

    try {
      const response = await firstValueFrom(
        this.http.get<AccessEventPage>(
          `${this.endpoint}/events`,
          { params },
        ),
      );

      if (version !== this.historyRequestVersion) {
        return;
      }

      this.events.set(response.items);
      this.total.set(response.total);
      this.totalPages.set(response.total_pages);
    } catch {
      if (version === this.historyRequestVersion) {
        this.historyError.set(
          'Não foi possível carregar o histórico de atividades.',
        );
      }
    } finally {
      if (version === this.historyRequestVersion) {
        this.historyLoading.set(false);
      }
    }
  }

  changePeriod(value: number): void {
    const days = Number(value);

    if ([7, 15, 30].includes(days)) {
      this.days.set(days);
    }
  }

  filterUser(userId: string): void {
    this.selectedUserId.set(userId);
    this.page.set(1);

    void this.loadHistory();
  }

  filterEvent(eventType: string): void {
    this.selectedEventType.set(eventType);
    this.page.set(1);

    void this.loadHistory();
  }

  clearFilters(): void {
    this.selectedUserId.set('');
    this.selectedEventType.set('');
    this.page.set(1);

    void this.loadHistory();
  }

  changePage(page: number): void {
    if (page < 1 || page > this.totalPages()) {
      return;
    }

    this.page.set(page);

    void this.loadHistory();
  }

  eventLabel(eventType: string): string {
    return EVENT_LABELS[eventType] ?? eventType;
  }

  utcDate(value: string): string {
    return /(?:Z|[+-]\d{2}:\d{2})$/i.test(value)
      ? value
      : `${value}Z`;
  }

  dailyPercentage(value: number): number {
    return (value / this.maxDailyActivity()) * 100;
  }

  userPercentage(value: number): number {
    return (value / this.maxUserActivity()) * 100;
  }
}
