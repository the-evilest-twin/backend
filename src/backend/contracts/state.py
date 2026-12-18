from pydantic import BaseModel, ConfigDict, Field


class State(BaseModel):
    """State (σ) as reported by the robot.

    Mirrors the telemetry packet defined in the Physical Twin Signal
    Interface Specification v0.1. Field names follow the
    ``component_location_quantity_unit`` convention.
    """

    model_config = ConfigDict(extra="forbid", frozen=True)

    # Packet metadata
    timestamp_ms: int = Field(ge=0, description="Measurement time in milliseconds")
    sequence_id: int = Field(ge=0, description="Telemetry packet sequence number")

    # Ultrasonic
    us_front_distance_mm: int = Field(
        ge=30, le=2500, description="Front ultrasonic distance in mm"
    )

    # Motor RL (rear left)
    motor_rl_speed_deg_s: int = Field(
        description="Rear left motor output shaft speed in deg/s"
    )
    motor_rl_angle_deg: int = Field(
        description="Rear left motor output shaft angle in deg"
    )

    # Motor RR (rear right)
    motor_rr_speed_deg_s: int = Field(
        description="Rear right motor output shaft speed in deg/s"
    )
    motor_rr_angle_deg: int = Field(
        description="Rear right motor output shaft angle in deg"
    )

    # Motor steer
    motor_steer_speed_deg_s: int = Field(
        description="Steering motor speed in deg/s"
    )
    motor_steer_angle_deg: int = Field(
        description="Steering motor angle in deg (not the wheel steering angle)"
    )

    # Infrared
    ir_proximity_pct: int = Field(
        ge=0, le=100, description="Infrared proximity, relative 0-100 %"
    )

    # Gyroscope
    gyro_yaw_rate_deg_s: int = Field(description="Gyroscope yaw rate in deg/s")
    gyro_yaw_angle_deg: int = Field(
        description="Gyroscope yaw angle in deg, relative to its reference position"
    )