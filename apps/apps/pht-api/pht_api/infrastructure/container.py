from collections.abc import Mapping
from contextlib import asynccontextmanager
from logging import getLogger
from typing import TYPE_CHECKING, Any, AsyncGenerator

if TYPE_CHECKING:
    from fastapi import FastAPI

from dependency_injector import containers, providers
from loguru import logger as loguru_logger
from pwdlib import PasswordHash

from pht_api.application.analytics_services import (
    BiomarkerCreatorService,
    DehydrationStateCreatorService,
    PatientAnalyticsReaderService,
    PopulationDehydrationCreatorService,
)
from pht_api.application.audit_services import EventsReaderService
from pht_api.application.measurement_services import MeasurementCreatorService
from pht_api.application.patient_services import (
    PatientAlertThresholdsCreatorService,
    PatientAlertThresholdsDeleterService,
    PatientAlertThresholdsReaderService,
    PatientAlertThresholdsUpdaterService,
    PatientBiomarkersReaderService,
    PatientDailyProfileCompleterService,
    PatientDailyProfileUpdaterService,
    PatientDehydrationStatesReaderService,
    PatientDeleterService,
    PatientHistoryCompleterService,
    PatientHistoryUpdaterService,
    PatientListerService,
    PatientPopulationDehydrationReaderService,
    PatientPractitionerAssignService,
    PatientPractitionersListerService,
    PatientPractitionerUnassignService,
    PatientReaderService,
)
from pht_api.application.persona_services import (
    PersonaConsentAcceptorService,
    PersonaCreatorService,
    PersonaDeleterService,
    PersonaGuardService,
    PersonaListerService,
    PersonaReaderService,
    PersonaUpdaterService,
)
from pht_api.application.practitioner_services import (
    PractitionerDeleterService,
    PractitionerGuardService,
    PractitionerListerService,
    PractitionerPatientsListerService,
    PractitionerReaderService,
)
from pht_api.application.user_services import (
    SendWelcomeEmailService,
    UserAuthenticatorService,
    UserCreatorService,
    UserDeleterService,
    UserImpersonatorService,
    UserListerService,
    UserPasswordUpdaterService,
    UserReaderService,
    UserUpdaterService,
)
from pht_api.infrastructure.azure_blob_measurement_repository import AzureBlobMeasurementRepository
from pht_api.infrastructure.azure_blob_utils import azure_blob_service_client_ctx
from pht_api.infrastructure.azure_graph_email_sender import AzureGraphEmailSender
from pht_api.infrastructure.azure_graph_utils import azure_graph_service_client_ctx
from pht_api.infrastructure.chain_event_bus import EventBusChain
from pht_api.infrastructure.env import Env
from pht_api.infrastructure.jwt_token_generator import JwtTokenGenerator
from pht_api.infrastructure.logger_event_bus import LoggerEventBus
from pht_api.infrastructure.postgres_biomarker_repository import PostgresBiomarkerRepository
from pht_api.infrastructure.postgres_dehydration_state_repository import PostgresDehydrationStateRepository
from pht_api.infrastructure.postgres_event_bus import PostgresEventBus
from pht_api.infrastructure.postgres_event_repository import PostgresEventRepository
from pht_api.infrastructure.postgres_measurement_patient_repository import PostgresMeasurementPatientRepository
from pht_api.infrastructure.postgres_patient_alert_thresholds_repository import (
    PostgresPatientAlertThresholdsRepository,
)
from pht_api.infrastructure.postgres_patient_repository import PostgresPatientRepository
from pht_api.infrastructure.postgres_persona_repository import PostgresPersonaRepository
from pht_api.infrastructure.postgres_population_dehydration_repository import (
    PostgresPopulationDehydrationRepository,
)
from pht_api.infrastructure.postgres_practitioner_repository import PostgresPractitionerRepository
from pht_api.infrastructure.postgres_user_repository import PostgresUserRepository
from pht_api.infrastructure.postgres_utils import postgres_database_pool_ctx
from pht_api.shared.actor import ActorType, actor_set_request_scoped
from pht_api.shared.correlation_id import correlation_id_get_request_scoped
from pht_api.shared.pwdlib_password_hasher import PwdlibPasswordHasher

getLogger("azure").propagate = False


class Container(containers.DeclarativeContainer):
    # infrastructure
    env = providers.Singleton(Env)

    logger = providers.Singleton(lambda: loguru_logger)

    postgres_database_pool = providers.Resource(
        postgres_database_pool_ctx,
        env=env,
    )

    azure_graph_service_client = providers.Resource(
        azure_graph_service_client_ctx,
        env=env,
    )

    azure_blob_service_client = providers.Resource(
        azure_blob_service_client_ctx,
        env=env,
    )

    password_hasher = providers.Factory(
        PwdlibPasswordHasher,
        hasher=PasswordHash.recommended(),
    )

    user_repository = providers.Factory(
        PostgresUserRepository,
        pool=postgres_database_pool,
    )

    email_sender = providers.Factory(
        AzureGraphEmailSender,
        client=azure_graph_service_client,
        sender=providers.Callable(lambda env_: env_.azure_graph_from, env),
    )

    token_generator = providers.Factory(
        JwtTokenGenerator,
        secret_key=providers.Callable(lambda env_: env_.jwt_secret_key, env),
        algorithm=providers.Callable(lambda env_: env_.jwt_algorithm, env),
        repository=user_repository,
    )

    logger_event_bus = providers.Factory(
        LoggerEventBus,
        logger=logger,
    )

    postgres_event_repository = providers.Factory(
        PostgresEventRepository,
        pool=postgres_database_pool,
    )

    postgres_event_bus = providers.Factory(
        PostgresEventBus,
        pool=postgres_database_pool,
    )

    event_bus = providers.Factory(
        EventBusChain,
        app_version=providers.Callable(lambda env_: env_.version, env),
        event_buses=providers.List(logger_event_bus, postgres_event_bus),
    )

    measurement_repository = providers.Factory(
        AzureBlobMeasurementRepository,
        client=azure_blob_service_client,
        container_name=providers.Callable(lambda env_: env_.azure_storage_container_name, env),
    )

    measurement_patient_repository = providers.Factory(
        PostgresMeasurementPatientRepository,
        pool=postgres_database_pool,
        password_hasher=password_hasher,
        event_bus=event_bus,
    )

    persona_repository = providers.Factory(
        PostgresPersonaRepository,
        pool=postgres_database_pool,
    )

    patient_repository = providers.Factory(
        PostgresPatientRepository,
        pool=postgres_database_pool,
    )

    patient_alert_thresholds_repository = providers.Factory(
        PostgresPatientAlertThresholdsRepository,
        pool=postgres_database_pool,
    )

    practitioner_repository = providers.Factory(
        PostgresPractitionerRepository,
        pool=postgres_database_pool,
    )

    biomarker_repository = providers.Factory(
        PostgresBiomarkerRepository,
        pool=postgres_database_pool,
    )

    dehydration_state_repository = providers.Factory(
        PostgresDehydrationStateRepository,
        pool=postgres_database_pool,
    )

    population_dehydration_repository = providers.Factory(
        PostgresPopulationDehydrationRepository,
        pool=postgres_database_pool,
    )

    # application

    user_creator_service = providers.Factory(
        UserCreatorService,
        repository=user_repository,
        hasher=password_hasher,
        event_bus=event_bus,
    )

    user_authenticator_service = providers.Factory(
        UserAuthenticatorService,
        repository=user_repository,
        hasher=password_hasher,
        tokenizer=token_generator,
        event_bus=event_bus,
    )

    user_impersonator_service = providers.Factory(
        UserImpersonatorService,
        repository=user_repository,
        tokenizer=token_generator,
        event_bus=event_bus,
    )

    user_password_updater_service = providers.Factory(
        UserPasswordUpdaterService,
        repository=user_repository,
        hasher=password_hasher,
        event_bus=event_bus,
    )

    user_updater_service = providers.Factory(
        UserUpdaterService,
        repository=user_repository,
        event_bus=event_bus,
    )

    send_welcome_email_service = providers.Factory(
        SendWelcomeEmailService,
        repository=user_repository,
        email_sender=email_sender,
        event_bus=event_bus,
        hasher=password_hasher,
    )

    user_deleter_service = providers.Factory(
        UserDeleterService,
        repository=user_repository,
        event_bus=event_bus,
    )

    user_lister_service = providers.Factory(
        UserListerService,
        repository=user_repository,
    )

    user_reader_service = providers.Factory(
        UserReaderService,
        repository=user_repository,
    )

    measurement_creator_service = providers.Factory(
        MeasurementCreatorService,
        repository=measurement_repository,
        event_bus=event_bus,
        measurement_patient_repository=measurement_patient_repository,
    )

    biomarker_creator_service = providers.Factory(
        BiomarkerCreatorService,
        repository=biomarker_repository,
        patient_repository=patient_repository,
        event_bus=event_bus,
    )

    dehydration_state_creator_service = providers.Factory(
        DehydrationStateCreatorService,
        repository=dehydration_state_repository,
        patient_repository=patient_repository,
        event_bus=event_bus,
    )

    population_dehydration_creator_service = providers.Factory(
        PopulationDehydrationCreatorService,
        repository=population_dehydration_repository,
        event_bus=event_bus,
    )

    patient_analytics_reader_service = providers.Factory(
        PatientAnalyticsReaderService,
        patient_repository=patient_repository,
        biomarker_repository=biomarker_repository,
        dehydration_state_repository=dehydration_state_repository,
        population_dehydration_repository=population_dehydration_repository,
    )

    patient_biomarkers_reader_service = providers.Factory(
        PatientBiomarkersReaderService,
        patient_repository=patient_repository,
        biomarker_repository=biomarker_repository,
    )

    patient_dehydration_states_reader_service = providers.Factory(
        PatientDehydrationStatesReaderService,
        patient_repository=patient_repository,
        dehydration_state_repository=dehydration_state_repository,
    )

    patient_population_dehydration_reader_service = providers.Factory(
        PatientPopulationDehydrationReaderService,
        patient_repository=patient_repository,
        population_dehydration_repository=population_dehydration_repository,
    )

    events_reader_service = providers.Factory(
        EventsReaderService,
        repository=postgres_event_repository,
    )

    persona_creator_service = providers.Factory(
        PersonaCreatorService,
        repository=persona_repository,
        event_bus=event_bus,
    )

    persona_consent_acceptor_service = providers.Factory(
        PersonaConsentAcceptorService,
        repository=persona_repository,
        event_bus=event_bus,
    )

    persona_guard_service = providers.Factory(
        PersonaGuardService,
        repository=persona_repository,
    )

    persona_reader_service = providers.Factory(
        PersonaReaderService,
        repository=persona_repository,
    )

    persona_lister_service = providers.Factory(
        PersonaListerService,
        repository=persona_repository,
    )

    persona_updater_service = providers.Factory(
        PersonaUpdaterService,
        repository=persona_repository,
        event_bus=event_bus,
    )

    persona_deleter_service = providers.Factory(
        PersonaDeleterService,
        repository=persona_repository,
        event_bus=event_bus,
    )

    patient_reader_service = providers.Factory(
        PatientReaderService,
        repository=patient_repository,
    )

    patient_lister_service = providers.Factory(
        PatientListerService,
        repository=patient_repository,
        persona_repository=persona_repository,
    )

    patient_practitioners_lister_service = providers.Factory(
        PatientPractitionersListerService,
        persona_repository=persona_repository,
        patient_repository=patient_repository,
        practitioner_repository=practitioner_repository,
    )

    patient_daily_profile_completer_service = providers.Factory(
        PatientDailyProfileCompleterService,
        repository=patient_repository,
        event_bus=event_bus,
    )

    patient_history_completer_service = providers.Factory(
        PatientHistoryCompleterService,
        repository=patient_repository,
        event_bus=event_bus,
    )

    patient_daily_profile_updater_service = providers.Factory(
        PatientDailyProfileUpdaterService,
        repository=patient_repository,
        event_bus=event_bus,
    )

    patient_history_updater_service = providers.Factory(
        PatientHistoryUpdaterService,
        repository=patient_repository,
        event_bus=event_bus,
    )

    patient_alert_thresholds_reader_service = providers.Factory(
        PatientAlertThresholdsReaderService,
        repository=patient_alert_thresholds_repository,
    )

    patient_alert_thresholds_creator_service = providers.Factory(
        PatientAlertThresholdsCreatorService,
        repository=patient_alert_thresholds_repository,
        event_bus=event_bus,
    )

    patient_alert_thresholds_updater_service = providers.Factory(
        PatientAlertThresholdsUpdaterService,
        repository=patient_alert_thresholds_repository,
        event_bus=event_bus,
    )

    patient_alert_thresholds_deleter_service = providers.Factory(
        PatientAlertThresholdsDeleterService,
        repository=patient_alert_thresholds_repository,
        event_bus=event_bus,
    )

    practitioner_guard_service = providers.Factory(
        PractitionerGuardService,
        persona_repository=persona_repository,
        practitioner_repository=practitioner_repository,
    )

    practitioner_lister_service = providers.Factory(
        PractitionerListerService,
        persona_repository=persona_repository,
        practitioner_repository=practitioner_repository,
    )

    practitioner_patients_lister_service = providers.Factory(
        PractitionerPatientsListerService,
        persona_repository=persona_repository,
        practitioner_repository=practitioner_repository,
        patient_repository=patient_repository,
    )

    practitioner_reader_service = providers.Factory(
        PractitionerReaderService,
        guard=practitioner_guard_service,
        practitioner_repository=practitioner_repository,
    )

    practitioner_deleter_service = providers.Factory(
        PractitionerDeleterService,
        practitioner_repository=practitioner_repository,
        event_bus=event_bus,
    )

    patient_deleter_service = providers.Factory(
        PatientDeleterService,
        repository=patient_repository,
        event_bus=event_bus,
    )

    patient_practitioner_assign_service = providers.Factory(
        PatientPractitionerAssignService,
        patient_repository=patient_repository,
        practitioner_repository=practitioner_repository,
        event_bus=event_bus,
    )

    patient_practitioner_unassign_service = providers.Factory(
        PatientPractitionerUnassignService,
        patient_repository=patient_repository,
        practitioner_repository=practitioner_repository,
        event_bus=event_bus,
    )


@asynccontextmanager
async def container_lifespan(app: "FastAPI") -> AsyncGenerator[Mapping[str, Any], None]:
    container = Container()
    container.wire(packages=["pht_api"])

    try:
        actor_set_request_scoped(ActorType.SYSTEM, correlation_id_get_request_scoped().value)

        await container.postgres_database_pool()
        await container.azure_graph_service_client()  # type: ignore
        await container.azure_blob_service_client()  # type: ignore

        if hasattr(app, "state"):
            app.state.container = container
        yield {"container": container}
    finally:
        container.postgres_database_pool.shutdown()
        container.azure_graph_service_client.shutdown()
        container.azure_blob_service_client.shutdown()

        container.unwire()
